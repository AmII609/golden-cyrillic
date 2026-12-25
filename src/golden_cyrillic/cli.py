"""Command-line interface for Golden Ratio Calligraphy generator & font compiler."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

from .font_compiler import compile_phi_chancery
from .renderer import export_all


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="golden-cyrillic",
        description="Generate Golden Ratio (φ) SVGs, interactive studio, and compiled Phi Chancery OTF/TTF/WOFF2 fonts.",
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
    parser.add_argument(
        "--skip-fonts",
        action="store_true",
        help="Skip OTF/TTF/WOFF2 compilation.",
    )
    args = parser.parse_args(argv)
    root = args.out.resolve()

    result = export_all(root, write_boards=args.boards)
    print(f"Generated {result['svg_count']} SVG files.")
    print(f"Interactive Type Studio: {result['studio_path']}")

    if not args.skip_fonts:
        fonts_dir = root / "fonts"
        font_res = compile_phi_chancery(fonts_dir)
        docs_fonts = root / "docs" / "fonts"
        docs_fonts.mkdir(parents=True, exist_ok=True)
        for key in ("otf", "ttf", "woff2"):
            shutil.copy2(font_res[key], docs_fonts / font_res[key].name)
        print(
            f"Compiled Phi Chancery ({font_res['glyph_count']} glyphs): "
            f"{font_res['otf'].name}, {font_res['ttf'].name}, {font_res['woff2'].name}"
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
