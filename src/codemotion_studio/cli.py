"""Command-line entry point for CodeMotion Studio."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="codemotion",
        description="Validate and inspect CodeMotion Studio project files.",
    )
    parser.add_argument(
        "project",
        nargs="?",
        default="project.json",
        help="Path to a project configuration file (default: project.json).",
    )
    args = parser.parse_args()

    project_path = Path(args.project)
    if not project_path.is_file():
        parser.error(f"project file not found: {project_path}")

    try:
        project = json.loads(project_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        parser.error(f"invalid JSON in {project_path}: {exc}")

    print(f"Project: {project.get('name', 'Untitled')}")
    print(f"Resolution: {project.get('render', {}).get('width')}x"
          f"{project.get('render', {}).get('height')}")
    print(f"Frame rate: {project.get('render', {}).get('fps')} fps")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
