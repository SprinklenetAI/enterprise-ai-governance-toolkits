#!/usr/bin/env python3
"""Validate data files, spreadsheets, JSON schema, Markdown guides, and hygiene."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import stat
import sys
from pathlib import Path

import openpyxl

REPO_ROOT = Path(__file__).resolve().parent.parent

# Expected workbooks: stem -> (csv_rows_including_header, xlsx_sheet_count, canonical_guide_url, briefing_url)
EXPECTED_WORKBOOKS: dict[str, tuple[int, int, str, str]] = {
    "enterprise-ai-control-plane-specification-checklist": (
        13,
        4,
        "https://sprinklenet.com/enterprise-ai-control-plane/",
        "https://newsletter.sprinklenet.com/p/enterprise-ai-control-plane-permissions-audit-trails",
    ),
    "agentic-ai-audit-trail-control-matrix": (
        13,
        4,
        "https://sprinklenet.com/agentic-ai-guardrails-audit-trails/",
        "https://newsletter.sprinklenet.com/p/enterprise-ai-control-plane-permissions-audit-trails",
    ),
    "federal-ai-acquisition-ato-readiness-workbook": (
        19,
        4,
        "https://sprinklenet.com/federal-ai-acquisition-ato-playbook/",
        "https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag",
    ),
    "federal-ai-use-case-inventory-template": (
        30,
        5,
        "https://sprinklenet.com/federal-ai-use-case-inventory-template/",
        "https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag",
    ),
    "ai-governance-board-charter-template": (
        30,
        4,
        "https://sprinklenet.com/ai-governance-board-charter-template/",
        "https://newsletter.sprinklenet.com/p/iso-42001-copilot-erp-enterprise-ai-readiness",
    ),
    "gsa-onegov-usai-mas-comparison": (
        7,
        5,
        "https://sprinklenet.com/gsa-onegov-usai-vs-mas-ai-services/",
        "https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag",
    ),
    "gsar-552-239-7001-flowdown-checklist": (
        27,
        1,
        "https://sprinklenet.com/gsa-llm-clause-552-239-7001/",
        "https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag",
    ),
    "iso-42001-nist-ai-rmf-crosswalk": (
        73,
        3,
        "https://sprinklenet.com/iso-42001-nist-ai-rmf-crosswalk/",
        "https://newsletter.sprinklenet.com/p/iso-42001-copilot-erp-enterprise-ai-readiness",
    ),
    "microsoft-365-copilot-readiness-checklist": (
        17,
        2,
        "https://sprinklenet.com/microsoft-365-copilot-regulated-data/",
        "https://newsletter.sprinklenet.com/p/iso-42001-copilot-erp-enterprise-ai-readiness",
    ),
    "omb-ai-requirements-comparison": (
        11,
        2,
        "https://sprinklenet.com/federal-ai-mandate-implementation-guide/",
        "https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag",
    ),
    "rag-ato-control-checklist": (
        17,
        2,
        "https://sprinklenet.com/rag-inside-your-ato-boundary/",
        "https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag",
    ),
    "sprinklenet-enterprise-rag-evaluation-checklist": (
        13,
        4,
        "https://sprinklenet.com/enterprise-rag-platform-evaluation/",
        "https://newsletter.sprinklenet.com/p/enterprise-ai-control-plane-permissions-audit-trails",
    ),
    "sprinklenet-genai-model-risk-checklist": (
        22,
        3,
        "https://sprinklenet.com/genai-model-risk-management-banks/",
        "https://newsletter.sprinklenet.com/p/bank-genai-model-risk-sr-26-2-control-layer",
    ),
    "sprinklenet-si-rmf-2-0-ipd-comment-worksheet": (
        73,
        3,
        "https://sprinklenet.com/si-rmf-2-0-draft-summary/",
        "https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag",
    ),
    "state-ai-policy-procurement-checklist": (
        28,
        4,
        "https://sprinklenet.com/state-government-ai-policy/",
        "https://newsletter.sprinklenet.com/",
    ),
}

MODEL_RETIREMENTS_CANONICAL_URL = "https://sprinklenet.com/model-continuity-check/"
MODEL_RETIREMENTS_BRIEFING_URL = "https://newsletter.sprinklenet.com/"
EXPECTED_MODEL_COUNT = 91
EXPECTED_MODEL_KEYS = {
    "provider",
    "platform",
    "model_id",
    "shutdown_date",
    "date_qualifier",
    "recommended_replacement",
    "source_url",
}

BANNED_PROSE_WORDS = (
    "delve",
    "landscape",
    "tapestry",
    "synergy",
    "underscore",
    "seamlessly",
    "testament",
    "game-changer",
    "TBD",
    "Illustrative",
    "Sample",
    "Example",
    "EdTech",
)
BANNED_PROSE_RE = re.compile(
    r"\b(?:" + "|".join(re.escape(word) for word in BANNED_PROSE_WORDS) + r")\b",
    re.IGNORECASE,
)

ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LOCAL_PATH_RE = re.compile(r"(?:/Users/|/home/|C:\\)")
DOUBLE_HYPHEN_DASH_RE = re.compile(r"(?<=\S)\s--\s(?=\S)")
SECRET_PATTERN_RE = re.compile(
    r"(?:BEGIN [A-Z ]*PRIVATE KEY|ks_live_[A-Za-z0-9_-]{8,}|ghp_[A-Za-z0-9]{20,})"
)
MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")

FORBIDDEN_FILENAMES = {".env", ".DS_Store"}
FORBIDDEN_SUFFIXES = {".pem", ".key", ".p12", ".pfx"}
TEXT_SCAN_SUFFIXES = {".md", ".py", ".yml", ".yaml", ".csv", ".json", ".txt"}
PROSE_EXEMPT_FILES = {"LICENSE", "LICENSE-CODE", "LICENSE-CONTENT"}


def check_mode_0644(path: Path, errors: list[str]) -> None:
    mode = stat.S_IMODE(path.stat().st_mode)
    if mode != 0o644:
        errors.append(f"{path.relative_to(REPO_ROOT)}: expected mode 0644, found {oct(mode)}")


def check_no_dashes_or_local_paths(label: str, text: str, errors: list[str]) -> None:
    if "\u2014" in text:
        errors.append(f"{label}: contains forbidden em dash (U+2014)")
    if "\u2013" in text:
        errors.append(f"{label}: contains forbidden en dash (U+2013)")
    if DOUBLE_HYPHEN_DASH_RE.search(text):
        errors.append(f"{label}: contains double-hyphen em dash (' -- ')")
    if LOCAL_PATH_RE.search(text):
        errors.append(f"{label}: contains local filesystem path")


def validate_filesystem_hygiene(errors: list[str]) -> None:
    for root, dirs, files in os.walk(REPO_ROOT, followlinks=False):
        root_path = Path(root)
        if ".git" in dirs:
            dirs.remove(".git")
        for dirname in list(dirs):
            dir_path = root_path / dirname
            rel = dir_path.relative_to(REPO_ROOT)
            if dir_path.is_symlink():
                errors.append(f"{rel}: symlinks are forbidden")
                dirs.remove(dirname)
            elif dirname in {"__pycache__", "node_modules", ".venv", "venv"}:
                errors.append(f"{rel}: forbidden build or environment directory present")

        for filename in files:
            file_path = root_path / filename
            rel = file_path.relative_to(REPO_ROOT)
            if file_path.is_symlink():
                errors.append(f"{rel}: symlinks are forbidden")
                continue
            if filename in FORBIDDEN_FILENAMES or filename.startswith(".env."):
                errors.append(f"{rel}: forbidden environment or OS artifact file")
            if file_path.suffix.lower() in FORBIDDEN_SUFFIXES:
                errors.append(f"{rel}: forbidden secret or key file extension")

            is_text = file_path.suffix.lower() in TEXT_SCAN_SUFFIXES or filename in {
                "LICENSE",
                "LICENSE-CODE",
                "LICENSE-CONTENT",
                "NOTICE",
                ".gitignore",
            }
            if not is_text:
                continue

            raw = file_path.read_text(encoding="utf-8-sig")
            if file_path.resolve() != Path(__file__).resolve():
                check_no_dashes_or_local_paths(str(rel), raw, errors)
                if SECRET_PATTERN_RE.search(raw):
                    errors.append(f"{rel}: matches forbidden secret or token pattern")

            # Scan authored prose/docs/workflows for banned prose words.
            # Verbatim source data under data/, standard SPDX texts, and this validator script are excluded.
            in_data_dir = rel.parts and rel.parts[0] == "data"
            if (
                not in_data_dir
                and filename not in PROSE_EXEMPT_FILES
                and file_path.resolve() != Path(__file__).resolve()
            ):
                hits = sorted(set(BANNED_PROSE_RE.findall(raw)))
                if hits:
                    errors.append(f"{rel}: contains banned prose words: {', '.join(hits)}")


def validate_data_files(errors: list[str]) -> None:
    csv_dir = REPO_ROOT / "data" / "csv"
    xlsx_dir = REPO_ROOT / "data" / "xlsx"
    json_path = REPO_ROOT / "data" / "model-retirements.json"

    actual_csvs = {p.stem for p in csv_dir.glob("*.csv")} if csv_dir.is_dir() else set()
    actual_xlsxs = {p.stem for p in xlsx_dir.glob("*.xlsx")} if xlsx_dir.is_dir() else set()
    expected_stems = set(EXPECTED_WORKBOOKS.keys())

    if actual_csvs != expected_stems:
        errors.append(
            f"data/csv stem mismatch: missing={sorted(expected_stems - actual_csvs)}, "
            f"extra={sorted(actual_csvs - expected_stems)}"
        )
    if actual_xlsxs != expected_stems:
        errors.append(
            f"data/xlsx stem mismatch: missing={sorted(expected_stems - actual_xlsxs)}, "
            f"extra={sorted(actual_xlsxs - expected_stems)}"
        )

    for stem, (expected_rows, expected_sheets, _, _) in sorted(EXPECTED_WORKBOOKS.items()):
        csv_file = csv_dir / f"{stem}.csv"
        xlsx_file = xlsx_dir / f"{stem}.xlsx"

        if csv_file.is_file():
            check_mode_0644(csv_file, errors)
            try:
                with csv_file.open("r", encoding="utf-8-sig", newline="") as handle:
                    rows = list(csv.reader(handle))
            except Exception as exc:
                errors.append(f"data/csv/{stem}.csv: failed to parse CSV ({exc})")
            else:
                if len(rows) != expected_rows:
                    errors.append(
                        f"data/csv/{stem}.csv: expected {expected_rows} rows, found {len(rows)}"
                    )
                if not rows or not any(cell.strip() for cell in rows[0]):
                    errors.append(f"data/csv/{stem}.csv: missing header row")

        if xlsx_file.is_file():
            check_mode_0644(xlsx_file, errors)
            try:
                workbook = openpyxl.load_workbook(xlsx_file, data_only=True)
            except Exception as exc:
                errors.append(f"data/xlsx/{stem}.xlsx: failed to open workbook ({exc})")
            else:
                if len(workbook.sheetnames) != expected_sheets:
                    errors.append(
                        f"data/xlsx/{stem}.xlsx: expected {expected_sheets} sheets, "
                        f"found {len(workbook.sheetnames)} ({workbook.sheetnames})"
                    )
                props = workbook.properties
                for prop_name in ("creator", "lastModifiedBy", "title", "subject", "description", "keywords"):
                    prop_val = getattr(props, prop_name, None)
                    if isinstance(prop_val, str) and prop_val:
                        check_no_dashes_or_local_paths(
                            f"data/xlsx/{stem}.xlsx property:{prop_name}", prop_val, errors
                        )
                for sheet_name in workbook.sheetnames:
                    check_no_dashes_or_local_paths(
                        f"data/xlsx/{stem}.xlsx sheetname:{sheet_name}", sheet_name, errors
                    )
                    sheet = workbook[sheet_name]
                    if sheet.max_row < 1 or sheet.max_column < 1:
                        errors.append(f"data/xlsx/{stem}.xlsx sheet {sheet_name!r}: empty worksheet")
                    for row_idx, row in enumerate(sheet.iter_rows(values_only=True), start=1):
                        for col_idx, cell_val in enumerate(row, start=1):
                            if isinstance(cell_val, str) and cell_val:
                                check_no_dashes_or_local_paths(
                                    f"data/xlsx/{stem}.xlsx[{sheet_name}!R{row_idx}C{col_idx}]",
                                    cell_val,
                                    errors,
                                )

    if not json_path.is_file():
        errors.append("data/model-retirements.json: file is missing")
        return

    check_mode_0644(json_path, errors)
    try:
        payload = json.loads(json_path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"data/model-retirements.json: invalid JSON ({exc})")
        return

    if not isinstance(payload, dict):
        errors.append("data/model-retirements.json: top-level JSON value must be an object")
        return

    verified = payload.get("verified")
    if not isinstance(verified, str) or not ISO_DATE_RE.match(verified):
        errors.append(f"data/model-retirements.json: invalid 'verified' date ({verified!r})")

    models = payload.get("models")
    if not isinstance(models, list):
        errors.append("data/model-retirements.json: 'models' must be a list")
        return

    if len(models) != EXPECTED_MODEL_COUNT:
        errors.append(
            f"data/model-retirements.json: expected {EXPECTED_MODEL_COUNT} models, found {len(models)}"
        )

    for idx, entry in enumerate(models):
        if not isinstance(entry, dict):
            errors.append(f"data/model-retirements.json: models[{idx}] is not an object")
            continue
        missing_keys = EXPECTED_MODEL_KEYS - set(entry.keys())
        if missing_keys:
            errors.append(f"data/model-retirements.json: models[{idx}] missing keys {sorted(missing_keys)}")
            continue
        for req_str in ("provider", "platform", "model_id"):
            if not isinstance(entry[req_str], str) or not entry[req_str].strip():
                errors.append(f"data/model-retirements.json: models[{idx}].{req_str} must be non-empty string")
        if not isinstance(entry["shutdown_date"], str) or not ISO_DATE_RE.match(entry["shutdown_date"]):
            errors.append(
                f"data/model-retirements.json: models[{idx}].shutdown_date invalid ({entry['shutdown_date']!r})"
            )
        if not isinstance(entry["source_url"], str) or not entry["source_url"].startswith("https://"):
            errors.append(f"data/model-retirements.json: models[{idx}].source_url must be https URL")
        for opt_str in ("date_qualifier", "recommended_replacement"):
            if entry[opt_str] is not None and not isinstance(entry[opt_str], str):
                errors.append(f"data/model-retirements.json: models[{idx}].{opt_str} must be string or null")


def validate_markdown_links(md_path: Path, errors: list[str]) -> None:
    content = md_path.read_text(encoding="utf-8")
    rel_md = md_path.relative_to(REPO_ROOT)
    for match in MARKDOWN_LINK_RE.finditer(content):
        target = match.group(1).strip()
        if not target or target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        clean_target = target.split("#", 1)[0].split("?", 1)[0]
        if not clean_target:
            continue
        resolved = (md_path.parent / clean_target).resolve()
        try:
            resolved.relative_to(REPO_ROOT.resolve())
        except ValueError:
            errors.append(f"{rel_md}: relative link escapes repository root ({target})")
            continue
        if not resolved.exists():
            errors.append(f"{rel_md}: broken relative link ({target})")


def validate_guides_and_readme(errors: list[str]) -> None:
    readme_path = REPO_ROOT / "README.md"
    if not readme_path.is_file():
        errors.append("README.md: missing")
    else:
        validate_markdown_links(readme_path, errors)
        readme_text = readme_path.read_text(encoding="utf-8")
        for required_url in ("https://sprinklenet.com", "https://newsletter.sprinklenet.com/"):
            if required_url not in readme_text:
                errors.append(f"README.md: missing required URL {required_url}")

    guides_dir = REPO_ROOT / "guides"
    expected_guides = {f"{stem}.md" for stem in EXPECTED_WORKBOOKS} | {"model-retirements.md"}
    actual_guides = {p.name for p in guides_dir.glob("*.md")} if guides_dir.is_dir() else set()

    if actual_guides != expected_guides:
        errors.append(
            f"guides/ mismatch: missing={sorted(expected_guides - actual_guides)}, "
            f"extra={sorted(actual_guides - expected_guides)}"
        )

    for stem, (_, _, canonical_url, briefing_url) in sorted(EXPECTED_WORKBOOKS.items()):
        guide_path = guides_dir / f"{stem}.md"
        if not guide_path.is_file():
            continue
        validate_markdown_links(guide_path, errors)
        text = guide_path.read_text(encoding="utf-8")
        if canonical_url not in text:
            errors.append(f"guides/{stem}.md: missing canonical buyer guide URL {canonical_url}")
        if briefing_url not in text:
            errors.append(f"guides/{stem}.md: missing briefing URL {briefing_url}")
        for rel_data in (f"../data/xlsx/{stem}.xlsx", f"../data/csv/{stem}.csv"):
            if rel_data not in text:
                errors.append(f"guides/{stem}.md: missing relative data link {rel_data}")

    mr_guide = guides_dir / "model-retirements.md"
    if mr_guide.is_file():
        validate_markdown_links(mr_guide, errors)
        mr_text = mr_guide.read_text(encoding="utf-8")
        if MODEL_RETIREMENTS_CANONICAL_URL not in mr_text:
            errors.append(
                f"guides/model-retirements.md: missing canonical URL {MODEL_RETIREMENTS_CANONICAL_URL}"
            )
        if MODEL_RETIREMENTS_BRIEFING_URL not in mr_text:
            errors.append(
                f"guides/model-retirements.md: missing briefing URL {MODEL_RETIREMENTS_BRIEFING_URL}"
            )
        if "../data/model-retirements.json" not in mr_text:
            errors.append("guides/model-retirements.md: missing relative link ../data/model-retirements.json")

    for required_root_file in ("LICENSE", "LICENSE-CONTENT", "LICENSE-CODE", "NOTICE", ".gitignore"):
        if not (REPO_ROOT / required_root_file).is_file():
            errors.append(f"{required_root_file}: missing required repository file")


def validate_sha256_parity(source_dir: Path, errors: list[str]) -> None:
    if not source_dir.is_dir():
        errors.append(f"--source-dir does not exist or is not a directory: {source_dir}")
        return

    pairs: list[tuple[Path, Path]] = []
    for stem in sorted(EXPECTED_WORKBOOKS):
        pairs.append((source_dir / f"{stem}.csv", REPO_ROOT / "data" / "csv" / f"{stem}.csv"))
        pairs.append((source_dir / f"{stem}.xlsx", REPO_ROOT / "data" / "xlsx" / f"{stem}.xlsx"))
    pairs.append((source_dir / "model-retirements.json", REPO_ROOT / "data" / "model-retirements.json"))

    for src_path, dst_path in pairs:
        if not src_path.is_file():
            errors.append(f"SHA-256 parity: source file missing ({src_path})")
            continue
        if not dst_path.is_file():
            errors.append(f"SHA-256 parity: destination file missing ({dst_path.relative_to(REPO_ROOT)})")
            continue
        src_hash = hashlib.sha256(src_path.read_bytes()).hexdigest()
        dst_hash = hashlib.sha256(dst_path.read_bytes()).hexdigest()
        if src_hash != dst_hash:
            errors.append(
                f"SHA-256 mismatch for {dst_path.relative_to(REPO_ROOT)}: {dst_hash} != {src_hash}"
            )


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate enterprise-ai-governance-toolkits repository.")
    parser.add_argument(
        "--source-dir",
        type=Path,
        default=None,
        help="Optional path to source data directory to verify byte-for-byte SHA-256 parity.",
    )
    args = parser.parse_args()

    errors: list[str] = []
    validate_filesystem_hygiene(errors)
    validate_data_files(errors)
    validate_guides_and_readme(errors)
    if args.source_dir is not None:
        validate_sha256_parity(args.source_dir, errors)

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issue(s)):", file=sys.stderr)
        for item in errors:
            print(f"  - {item}", file=sys.stderr)
        return 1

    print(
        "VALIDATION PASSED: 31 data files (15 CSV, 15 XLSX, 1 JSON with 91 models), "
        "16 guides, README, dual licenses, relative links, and hygiene checks verified."
    )
    if args.source_dir is not None:
        print("SHA-256 PARITY PASSED: all 31 data files match source byte-for-byte.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
