#!/usr/bin/env python3
"""Validate the local agent-kit package registry without external dependencies."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGES = ROOT / "packages"
FIELD_RE = re.compile(r"^(?P<key>[A-Za-z_][\w-]*):(?:\s*(?P<value>.*))?$")
LOCAL_DEP_RE = re.compile(r"(?:^|/)agent-kit/packages/([^/#]+)(?:#.*)?$")


def parse_manifest(path: Path) -> tuple[dict[str, str], list[str]]:
    """Read the small manifest subset needed by this repository audit."""
    fields: dict[str, str] = {}
    dependencies: list[str] = []
    in_apm_dependencies = False
    dependencies_indent = -1
    apm_indent = -1

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        indent = len(raw_line) - len(raw_line.lstrip())
        match = FIELD_RE.match(stripped)
        if indent == 0 and match:
            key = match.group("key")
            value = (match.group("value") or "").strip().strip("'\"")
            fields[key] = value
            in_apm_dependencies = key == "dependencies"
            dependencies_indent = indent if in_apm_dependencies else -1
            apm_indent = -1
            continue

        if in_apm_dependencies and indent <= dependencies_indent:
            in_apm_dependencies = False
            apm_indent = -1

        if in_apm_dependencies and stripped.startswith("apm:"):
            apm_indent = indent
            continue

        if in_apm_dependencies and apm_indent >= 0 and indent > apm_indent and stripped.startswith("- "):
            dependencies.append(stripped[2:].strip().strip("'\""))

    return fields, dependencies


def audit() -> list[str]:
    errors: list[str] = []
    if not PACKAGES.is_dir():
        return [f"missing packages directory: {PACKAGES}"]

    for path in PACKAGES.rglob("*"):
        if path.is_symlink():
            errors.append(f"symlink is not allowed under packages/: {path.relative_to(ROOT)}")

    package_dirs = sorted(path for path in PACKAGES.iterdir() if path.is_dir())
    manifests: dict[str, tuple[Path, list[str]]] = {}

    for package_dir in package_dirs:
        manifest_path = package_dir / "apm.yml"
        if not manifest_path.is_file():
            errors.append(f"missing apm.yml: {package_dir.relative_to(ROOT)}")
            continue

        fields, dependencies = parse_manifest(manifest_path)
        name = fields.get("name", "")
        version = fields.get("version", "")
        if not name:
            errors.append(f"missing name in {manifest_path.relative_to(ROOT)}")
        elif name in manifests:
            previous = manifests[name][0].relative_to(ROOT)
            errors.append(f"duplicate package name {name!r}: {previous} and {manifest_path.relative_to(ROOT)}")
        else:
            manifests[name] = (manifest_path, dependencies)
        if not version:
            errors.append(f"missing version in {manifest_path.relative_to(ROOT)}")

        skills_dir = package_dir / ".apm" / "skills"
        if skills_dir.is_dir():
            for skill_dir in sorted(path for path in skills_dir.iterdir() if path.is_dir()):
                skill_path = skill_dir / "SKILL.md"
                if not skill_path.is_file():
                    errors.append(f"missing SKILL.md: {skill_dir.relative_to(ROOT)}")
                    continue
                if not skill_path.read_text(encoding="utf-8").startswith("---\n"):
                    errors.append(f"SKILL.md must start with YAML frontmatter: {skill_path.relative_to(ROOT)}")

    local_names = set(manifests)
    for package_name, (manifest_path, dependencies) in sorted(manifests.items()):
        for dependency in dependencies:
            match = LOCAL_DEP_RE.search(dependency)
            if match and match.group(1) not in local_names:
                errors.append(
                    f"{manifest_path.relative_to(ROOT)}: {package_name!r} references "
                    f"missing local package {match.group(1)!r}"
                )

    return errors


def main() -> int:
    errors = audit()
    if errors:
        print("agent-kit audit failed:")
        for error in errors:
            print(f"  - {error}")
        return 1

    package_count = sum(1 for path in PACKAGES.iterdir() if path.is_dir())
    skill_count = sum(1 for _ in PACKAGES.glob("*/.apm/skills/*/SKILL.md"))
    print(f"agent-kit audit passed: {package_count} packages, {skill_count} skills, no symlinks")
    return 0


if __name__ == "__main__":
    sys.exit(main())

