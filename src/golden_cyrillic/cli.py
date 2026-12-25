"""Command-line interface for Golden Ratio Calligraphy generator."""

from __future__ import annotations

import argparse
from pathlib import Path

from .renderer import export_all


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="golden-cyrillic",
        description="Generate Golden Ratio (φ) Cyrillic & Latin calligraphic SVGs and interactive studio.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path.cwd(),
        help="Output project root directory (default: current directory).",
    )
    parser.add_argument(
        "--boards",
        action="store_true",
        help="Also emit temporary HTML boards under _boards/ for PNG asset rendering.",
    )
    args = parser.parse_args(argv)
    result = export_all(args.out.resolve(), write_boards=args.boards)
    print(f"Generated {result['svg_count']} SVG files.")
    print(f"Interactive Type Studio: {result['studio_path']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
