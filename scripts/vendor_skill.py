#!/usr/bin/env python3
"""Record reviewed upstream skill metadata without fetching remote content."""

from __future__ import annotations

import argparse
from pathlib import Path


def quote(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", required=True, help="Local skill name")
    parser.add_argument("--source", required=True, help="Upstream source, for example github:apache/hamilton")
    parser.add_argument("--path", required=True, help="Path to the upstream SKILL.md")
    parser.add_argument("--dest", required=True, type=Path, help="Local skill directory")
    parser.add_argument("--ref", default="main", help="Upstream Git ref")
    parser.add_argument("--license", default="unknown", help="Reviewed upstream license")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if ":" not in args.source:
        raise SystemExit("--source must use TYPE:LOCATION form, for example github:apache/hamilton")

    source_type, repo = args.source.split(":", 1)
    args.dest.mkdir(parents=True, exist_ok=True)
    upstream = args.dest / "upstream.yml"
    upstream.write_text(
        "\n".join(
            [
                f"source_type: {source_type}",
                f"repo: {repo}",
                f"path: {args.path}",
                f"ref: {args.ref}",
                f"license: {args.license}",
                f"notes: {quote('Vendored manually or used as reference; verify current content before updating.')}",
                "",
            ]
        ),
        encoding="utf-8",
    )

    print(f"Updated {upstream} for skill {args.name!r}.")
    print("TODO: remote fetch is intentionally not implemented; review and vendor upstream content manually.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

