#!/usr/bin/env python3
"""wiki_27 CI Linter — validates wikilinks, frontmatter schemas, _manifest.json,
SSOT counts, and ASCII filename policy across a local wiki_27 vault directory.

Usage:
  python3 wiki_lint.py --vault /path/to/wiki_27 [--deny-terms term1,term2]
"""

import argparse
import glob
import json
import os
import re
import sys
import unicodedata

WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")
FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"``[^\n]+?``|`[^`\n]+`")


def strip_code(text: str) -> str:
    text = FENCE_RE.sub("", text)
    text = INLINE_CODE_RE.sub("", text)
    return text


def parse_frontmatter(text: str):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return "UNCLOSED"
    fm_block = text[4:end]
    return set(re.findall(r"^([a-zA-Z0-9_]+):", fm_block, re.M))


def scan_vault(vault_dir: str, deny_terms: list[str]):
    errors = []
    warnings = []

    folders = {
        "00_Inbox": sorted(glob.glob(os.path.join(vault_dir, "00_Inbox", "*.md"))),
        "10_Core": sorted(glob.glob(os.path.join(vault_dir, "10_Core", "*.md"))),
        "20_Wiki": sorted(glob.glob(os.path.join(vault_dir, "20_Wiki", "*.md"))),
        "30_Sources": sorted(glob.glob(os.path.join(vault_dir, "30_Sources", "*.md"))),
        "root": sorted(glob.glob(os.path.join(vault_dir, "*.md"))),
    }

    all_files = {}
    for grp, paths in folders.items():
        for p in paths:
            # 한글 파일명은 macOS/Google Drive에서 NFD(자모 분리)로 저장되기도 한다.
            # NFC로 통일하지 않으면 타이핑한 NFC 링크와 글자가 같아도 일치하지 않으므로 정규화한다.
            stem = unicodedata.normalize("NFC", os.path.splitext(os.path.basename(p))[0])
            all_files[stem] = (grp, p)

    incoming = {stem: [] for stem in all_files}

    # 1. Wikilink integrity (ghost links & incoming count)
    for stem, (grp, p) in all_files.items():
        raw = open(p, encoding="utf-8").read()
        for i, line in enumerate(raw.splitlines(), 1):
            # Ignore code fences crudely by skipping if inside ``` block via full-text strip
            pass
        cleaned = strip_code(raw)
        for m in WIKILINK_RE.finditer(cleaned):
            target = unicodedata.normalize("NFC", m.group(1).strip())
            if target in all_files:
                incoming[target].append(stem)
            else:
                if unicodedata.normalize("NFC", os.path.basename(p)) == "환영합니다!.md":
                    warnings.append(f"GHOST_LINK(boilerplate): {grp}/{os.path.basename(p)} -> [[{target}]]")
                else:
                    errors.append(f"GHOST_LINK: {grp}/{os.path.basename(p)} -> [[{target}]]")

    # 2. Orphan notes in 20_Wiki (excluding HOME) and 30_Sources
    for stem, inc in incoming.items():
        grp, p = all_files[stem]
        if grp in ("20_Wiki", "30_Sources") and stem != "HOME" and len(inc) == 0:
            errors.append(f"ORPHAN_NOTE: {grp}/{os.path.basename(p)} has 0 incoming links")

    # 3. Frontmatter schema checks
    for p in folders["10_Core"]:
        name = os.path.basename(p)
        keys = parse_frontmatter(open(p, encoding="utf-8").read())
        if keys is None or keys == "UNCLOSED":
            errors.append(f"SCHEMA(10_Core): {name} missing/unclosed YAML frontmatter")
        elif not ({"title", "name"} & keys):
            errors.append(f"SCHEMA(10_Core): {name} requires 'title' or 'name'")

    for p in folders["20_Wiki"]:
        name = os.path.basename(p)
        keys = parse_frontmatter(open(p, encoding="utf-8").read())
        if keys is None or keys == "UNCLOSED":
            errors.append(f"SCHEMA(20_Wiki): {name} missing/unclosed YAML frontmatter")
            continue
        if "title" not in keys or "tags" not in keys:
            errors.append(f"SCHEMA(20_Wiki): {name} requires 'title' and 'tags'")
        if not ({"updated", "source_repo", "decision_date"} & keys):
            errors.append(f"SCHEMA(20_Wiki): {name} requires 'updated', 'source_repo', or 'decision_date'")

    src_req = {"title", "drive_id", "drive_url", "doc_type", "modified", "domain", "tags"}
    for p in folders["30_Sources"]:
        name = os.path.basename(p)
        keys = parse_frontmatter(open(p, encoding="utf-8").read())
        if keys is None or keys == "UNCLOSED":
            errors.append(f"SCHEMA(30_Sources): {name} missing/unclosed YAML frontmatter")
            continue
        missing = sorted(src_req - keys)
        if missing:
            errors.append(f"SCHEMA(30_Sources): {name} missing keys {missing}")

    # 4. _manifest.json sync check
    manifest_path = os.path.join(vault_dir, "30_Sources", "_manifest.json")
    if not os.path.exists(manifest_path):
        errors.append("MANIFEST_MISSING: 30_Sources/_manifest.json not found")
    else:
        manifest = json.load(open(manifest_path, encoding="utf-8"))
        # 매니페스트와 디스크 파일명을 모두 NFC로 맞춰서 비교한다 (자모 분리 차이로 생기는 가짜 드리프트 방지)
        m_files = {unicodedata.normalize("NFC", x["src_file"]) for x in manifest.get("sources", [])}
        actual_files = {unicodedata.normalize("NFC", os.path.basename(p)) for p in folders["30_Sources"]}
        if m_files != actual_files:
            errors.append(
                f"MANIFEST_DRIFT: only_in_manifest={sorted(m_files - actual_files)}, "
                f"only_on_disk={sorted(actual_files - m_files)}"
            )
        tombstones = set(manifest.get("tombstones", {}).keys())
        src_nums = sorted(
            int(re.search(r"SRC_(\d+)_", os.path.basename(p)).group(1))
            for p in folders["30_Sources"]
            if re.search(r"SRC_(\d+)_", os.path.basename(p))
        )
        if src_nums:
            for n in range(1, max(src_nums) + 1):
                key = f"SRC_{n:02d}"
                if n not in src_nums and key not in tombstones:
                    warnings.append(f"SRC_GAP_UNTRACKED: {key} missing and not in _manifest.json tombstones")

    # 5. SSOT count checks in HOME.md and MAP_wiki_27_*.md
    home_path = os.path.join(vault_dir, "20_Wiki", "HOME.md")
    if os.path.exists(home_path):
        home_txt = open(home_path, encoding="utf-8").read()
        expected = [
            ("10_Core", len(folders["10_Core"])),
            ("20_Wiki", len(folders["20_Wiki"])),
            ("30_Sources", len(folders["30_Sources"])),
        ]
        for label, cnt in expected:
            if not re.search(rf"`{label}/`[^\n]*{cnt}편", home_txt):
                errors.append(f"SSOT_DRIFT(HOME.md): `{label}/` count mismatch (expected {cnt}편)")

    for map_p in glob.glob(os.path.join(vault_dir, "20_Wiki", "MAP_wiki_27*.md")):
        map_txt = open(map_p, encoding="utf-8").read()
        total_md = sum(len(v) for v in folders.values())
        if f"{total_md}개" not in map_txt:
            errors.append(f"SSOT_DRIFT({os.path.basename(map_p)}): expected total {total_md}개")

    # 6. ASCII filename check for automation/core/code files
    for subdir in ["_ci", "10_Core"]:
        for p in glob.glob(os.path.join(vault_dir, subdir, "*")):
            if os.path.isfile(p) and not os.path.basename(p).isascii():
                errors.append(f"ASCII_FILENAME: {subdir}/{os.path.basename(p)} must be ASCII")

    # 7. Optional sensitive identifier scan
    if deny_terms:
        for grp in ["00_Inbox", "20_Wiki", "30_Sources"]:
            for p in folders[grp]:
                txt = open(p, encoding="utf-8").read()
                hits = [t for t in deny_terms if t and t in txt]
                if hits:
                    warnings.append(f"IDENTIFIER_HIT: {grp}/{os.path.basename(p)} matched {len(hits)} term(s)")

    return {
        "counts": {k: len(v) for k, v in folders.items()},
        "total_md": sum(len(v) for v in folders.values()),
        "errors": errors,
        "warnings": warnings,
    }


def main():
    parser = argparse.ArgumentParser(description="wiki_27 CI Linter")
    parser.add_argument("--vault", required=True, help="Path to local wiki_27 root")
    parser.add_argument("--deny-terms", default="", help="Comma-separated identifier terms to warn on")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    terms = [t.strip() for t in args.deny_terms.split(",") if t.strip()]
    res = scan_vault(args.vault, terms)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(f"Scanned {res['total_md']} markdown files: {res['counts']}")
        print(f"Errors: {len(res['errors'])}, Warnings: {len(res['warnings'])}")
        for e in res["errors"]:
            print("  [ERROR]", e)
        for w in res["warnings"]:
            print("  [WARN] ", w)
    sys.exit(1 if res["errors"] else 0)


if __name__ == "__main__":
    main()
