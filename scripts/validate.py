#!/usr/bin/env python3
"""Validate the palette files in this repository.

Checks every *.json beside this script's parent folder against the Spotifast
custom theme format documented in README.md, and exits non-zero on the first
problem so CI fails loudly instead of shipping a palette Spotifast would skip.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

MAX_FILE_BYTES = 64 * 1024
MAX_FILES = 128
TOKENS = {
    "window",
    "panel",
    "surface",
    "surface_hover",
    "surface_active",
    "outline",
    "text",
    "secondary",
    "dim",
    "accent",
    "accent_hover",
    "on_accent",
    "danger",
    "warning",
    "overlay",
    "shadow",
    "tint",
}
COLOR = re.compile(r"^#[0-9A-Fa-f]{6}([0-9A-Fa-f]{2})?$")
ROOT = Path(__file__).resolve().parent.parent


def fail(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    files = sorted(ROOT.glob("*.json"))
    if not files:
        fail(f"no palette files found in {ROOT}")
    if len(files) > MAX_FILES:
        fail(f"{len(files)} palette files; Spotifast reads at most {MAX_FILES}")

    seen: set[str] = set()
    for path in files:
        size = path.stat().st_size
        if size > MAX_FILE_BYTES:
            fail(f"{path.name}: {size} bytes, over the {MAX_FILE_BYTES}-byte limit")

        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as error:
            fail(f"{path.name}: not valid UTF-8 JSON ({error})")

        if not isinstance(data, dict):
            fail(f"{path.name}: top level must be an object")
        if data.get("base") not in {"dark", "light"}:
            fail(f"{path.name}: base must be \"dark\" or \"light\"")

        colors = data.get("colors")
        if not isinstance(colors, dict):
            fail(f"{path.name}: colors must be an object")

        unknown = set(colors) - TOKENS
        if unknown:
            fail(f"{path.name}: unknown colors: {', '.join(sorted(unknown))}")

        missing = TOKENS - set(colors)
        if missing:
            fail(f"{path.name}: missing colors: {', '.join(sorted(missing))}")

        for name, value in colors.items():
            if not isinstance(value, str) or not COLOR.match(value):
                fail(f"{path.name}: {name} = {value!r} is not #RRGGBB or #RRGGBBAA")

        if path.name in seen:
            fail(f"{path.name}: duplicate filename")
        seen.add(path.name)

        print(f"ok: {path.name} ({data['base']}, {len(colors)} colors, {size} B)")


if __name__ == "__main__":
    main()
