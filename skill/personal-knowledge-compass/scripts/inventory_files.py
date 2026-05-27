#!/usr/bin/env python3
"""Metadata-only file inventory for Personal Knowledge Compass.

The script does not read file contents. It summarizes paths, sizes, extensions,
modified times, categories, and sensitive-looking names so an agent can decide
what to inspect next.
"""

from __future__ import annotations

import argparse
import json
import os
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


IGNORE_DIRS = {
    ".git",
    ".hg",
    ".svn",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "dist",
    "build",
    "target",
    ".next",
    ".cache",
    "AppData",
    "Library",
}

SENSITIVE_NAME_HINTS = {
    ".env",
    "secret",
    "secrets",
    "token",
    "apikey",
    "api_key",
    "password",
    "passwd",
    "credential",
    "credentials",
    "auth",
    "private",
    "idcard",
    "身份证",
    "合同",
}

CATEGORY_EXTENSIONS = {
    "code": {".py", ".js", ".ts", ".tsx", ".jsx", ".java", ".go", ".rs", ".cpp", ".c", ".h", ".cs", ".php", ".rb", ".swift", ".kt", ".html", ".css", ".scss", ".vue", ".svelte"},
    "documents": {".md", ".txt", ".doc", ".docx", ".pdf", ".ppt", ".pptx", ".xls", ".xlsx", ".csv", ".tsv", ".rtf"},
    "media": {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".mp3", ".wav", ".m4a", ".mp4", ".mov", ".avi", ".mkv", ".flac"},
    "data": {".json", ".jsonl", ".xml", ".yaml", ".yml", ".toml", ".db", ".sqlite", ".parquet"},
    "design_cad": {".fig", ".sketch", ".psd", ".ai", ".dwg", ".dxf", ".step", ".stp", ".stl", ".obj", ".fbx", ".blend"},
    "archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
}


def category_for(path: Path) -> str:
    suffix = path.suffix.lower()
    for category, extensions in CATEGORY_EXTENSIONS.items():
        if suffix in extensions:
            return category
    return "other"


def looks_sensitive(path: Path) -> bool:
    lower = str(path).lower()
    return any(hint.lower() in lower for hint in SENSITIVE_NAME_HINTS)


def iso_time(ts: float) -> str:
    return datetime.fromtimestamp(ts, tz=timezone.utc).isoformat(timespec="seconds")


def scan(root: Path, max_files: int) -> dict[str, Any]:
    root = root.resolve()
    files: list[dict[str, Any]] = []
    skipped_dirs: Counter[str] = Counter()
    errors: list[str] = []

    for dirpath, dirnames, filenames in os.walk(root):
        current = Path(dirpath)
        kept_dirs = []
        for dirname in dirnames:
            if dirname in IGNORE_DIRS:
                skipped_dirs[dirname] += 1
            else:
                kept_dirs.append(dirname)
        dirnames[:] = kept_dirs

        for filename in filenames:
            if len(files) >= max_files:
                break
            path = current / filename
            try:
                stat = path.stat()
                rel = path.relative_to(root)
                files.append(
                    {
                        "path": str(rel),
                        "extension": path.suffix.lower() or "(none)",
                        "category": category_for(path),
                        "size_bytes": stat.st_size,
                        "modified_utc": iso_time(stat.st_mtime),
                        "sensitive_name": looks_sensitive(path),
                    }
                )
            except OSError as exc:
                errors.append(f"{path}: {exc}")
        if len(files) >= max_files:
            break

    by_category = Counter(item["category"] for item in files)
    by_extension = Counter(item["extension"] for item in files)
    by_top_dir = Counter(Path(item["path"]).parts[0] if Path(item["path"]).parts else "." for item in files)
    sensitive = [item for item in files if item["sensitive_name"]]
    recent = sorted(files, key=lambda item: item["modified_utc"], reverse=True)[:25]
    largest = sorted(files, key=lambda item: item["size_bytes"], reverse=True)[:25]

    return {
        "root": str(root),
        "file_count": len(files),
        "truncated": len(files) >= max_files,
        "category_counts": dict(by_category.most_common()),
        "extension_counts": dict(by_extension.most_common(25)),
        "top_directories": dict(by_top_dir.most_common(25)),
        "sensitive_name_candidates": sensitive[:50],
        "recent_files": recent,
        "largest_files": largest,
        "skipped_directories": dict(skipped_dirs.most_common()),
        "errors": errors[:50],
    }


def markdown_report(data: dict[str, Any]) -> str:
    lines = [
        "# File Inventory",
        "",
        f"- Root: `{data['root']}`",
        f"- Files scanned: {data['file_count']}",
        f"- Truncated: {data['truncated']}",
        "",
        "## Category Counts",
        "",
    ]
    for key, value in data["category_counts"].items():
        lines.append(f"- {key}: {value}")

    lines += ["", "## Top Extensions", ""]
    for key, value in data["extension_counts"].items():
        lines.append(f"- {key}: {value}")

    lines += ["", "## Top Directories", ""]
    for key, value in data["top_directories"].items():
        lines.append(f"- {key}: {value}")

    lines += ["", "## Sensitive-Looking Names", ""]
    sensitive = data["sensitive_name_candidates"]
    if sensitive:
        for item in sensitive[:20]:
            lines.append(f"- `{item['path']}`")
    else:
        lines.append("- None detected by name.")

    lines += ["", "## Recent Files", ""]
    for item in data["recent_files"][:15]:
        lines.append(f"- `{item['path']}` | {item['category']} | {item['modified_utc']}")

    lines += ["", "## Largest Files", ""]
    for item in data["largest_files"][:15]:
        mb = item["size_bytes"] / (1024 * 1024)
        lines.append(f"- `{item['path']}` | {mb:.1f} MB | {item['category']}")

    if data["skipped_directories"]:
        lines += ["", "## Skipped Directories", ""]
        for key, value in data["skipped_directories"].items():
            lines.append(f"- {key}: {value}")

    if data["errors"]:
        lines += ["", "## Errors", ""]
        for error in data["errors"][:10]:
            lines.append(f"- {error}")

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a metadata-only inventory of local files.")
    parser.add_argument("root", nargs="?", default=".", help="Root directory to scan.")
    parser.add_argument("--max-files", type=int, default=5000, help="Maximum number of files to scan.")
    parser.add_argument("--format", choices={"json", "markdown"}, default="json", help="Output format.")
    parser.add_argument("--output", help="Optional output path.")
    args = parser.parse_args()

    data = scan(Path(args.root), args.max_files)
    output = json.dumps(data, ensure_ascii=False, indent=2) if args.format == "json" else markdown_report(data)

    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
    else:
        print(output, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
