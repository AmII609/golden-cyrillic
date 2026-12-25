"""Verification tests for Golden Ratio identities, SVGs, and compiled Phi Chancery fonts."""

from __future__ import annotations

import math
import re
import tempfile
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET

from fontTools.ttLib import TTFont

from golden_cyrillic.font_compiler import compile_phi_chancery
from golden_cyrillic.math_phi import (
    ANGLE_BROAD_DEG,
    ANGLE_CHANCERY_DEG,
    CAP,
    DESC_CHANCERY,
    DESC_FULL,
    INV_PHI,
    INV_PHI2,
    INV_PHI3,
    OVERSHOOT,
    PHI,
    X_CHANCERY,
    X_HEIGHT,
)
from golden_cyrillic.phi_chancery_glyphs import build_phi_chancery_glyphs, build_phi_chancery_kerning
from golden_cyrillic.renderer import export_all
from golden_cyrillic.styles_bilingual import build_all_bilingual
from golden_cyrillic.styles_capitals import build_all_capitals

NUM_RE = re.compile(r"-?\d+(?:\.\d+)?")


class TestGoldenMath(unittest.TestCase):
    def test_phi_identities(self) -> None:
        self.assertAlmostEqual(PHI * PHI, PHI + 1.0, places=12)
        self.assertAlmostEqual(INV_PHI2 + INV_PHI3 + INV_PHI2, 1.0, places=12)
        self.assertAlmostEqual(X_HEIGHT / CAP, INV_PHI, places=12)
        self.assertAlmostEqual(DESC_FULL / CAP, INV_PHI3, places=12)
        self.assertAlmostEqual(X_CHANCERY / DESC_CHANCERY, PHI, places=12)
        self.assertAlmostEqual(OVERSHOOT / CAP, 1.0 / (PHI ** 8), places=12)

    def test_golden_nib_angles(self) -> None:
        self.assertAlmostEqual(ANGLE_BROAD_DEG, math.degrees(math.atan(INV_PHI)), places=9)
        self.assertAlmostEqual(ANGLE_CHANCERY_DEG, math.degrees(math.atan(1.0 / math.sqrt(PHI))), places=9)


class TestGlyphSystems(unittest.TestCase):
    def test_capitals_styles_complete_and_finite(self) -> None:
        styles = build_all_capitals()
        self.assertEqual(len(styles), 3)
        for st in styles:
            for ch in ("А", "О", "Д", "Я"):
                self.assertIn(ch, st["glyphs"])
                paths = st["glyphs"][ch]["paths"]
                self.assertGreater(len(paths), 0)
                for d in paths:
                    self.assertNotIn("nan", d.lower())
                    self.assertNotIn("inf", d.lower())
                    self.assertGreater(len(NUM_RE.findall(d)), 6)

    def test_bilingual_styles_complete_and_finite(self) -> None:
        styles = build_all_bilingual()
        self.assertEqual(len(styles), 6)
        required = set("KadorieКадурио")
        for st in styles:
            self.assertTrue(required.issubset(st["glyphs"].keys()))
            for ch in required:
                paths = st["glyphs"][ch]["paths"]
                self.assertGreater(len(paths), 0)
                for d in paths:
                    self.assertNotIn("nan", d.lower())
                    self.assertNotIn("inf", d.lower())
                    self.assertGreater(len(NUM_RE.findall(d)), 6)

    def test_end_to_end_export_produces_valid_svgs_and_studio(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            res = export_all(root, write_boards=False)
            self.assertEqual(res["svg_count"], 54)
            self.assertTrue(res["studio_path"].is_file())
            studio_html = res["studio_path"].read_text(encoding="utf-8")
            self.assertIn("Kadoorie", studio_html)
            self.assertIn("Кадури", studio_html)
            self.assertIn("Phi Chancery", studio_html)
            # Ensure inline <script> has valid JavaScript syntax (no unescaped newlines / duplicates)
            m = re.search(r"<script>([\s\S]*?)</script>", studio_html)
            self.assertIsNotNone(m)
            js_code = m.group(1)
            self.assertEqual(js_code.count("const FONT_SAMPLES"), 1)
            import shutil, subprocess
            if shutil.which("node"):
                proc = subprocess.run(
                    ["node", "-e", "new Function(require('fs').readFileSync(0,'utf8'))"],
                    input=js_code,
                    text=True,
                    encoding="utf-8",
                    capture_output=True,
                )
                self.assertEqual(proc.returncode, 0, f"Invalid JS in docs/index.html: {proc.stderr}")
            svgs = list((root / "svgs").rglob("*.svg"))
            self.assertEqual(len(svgs), 54)
            for svg_file in svgs:
                tree = ET.parse(svg_file)
                self.assertTrue(tree.getroot().tag.endswith("svg"))


class TestPhiChanceryFont(unittest.TestCase):
    def test_full_bilingual_charset_coverage(self) -> None:
        glyphs = build_phi_chancery_glyphs()
        cyr_upper = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
        cyr_lower = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
        lat_upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        lat_lower = "abcdefghijklmnopqrstuvwxyz"
        digits = "0123456789"
        for ch in cyr_upper + cyr_lower + lat_upper + lat_lower + digits + ".,:;!?—«»()φ№":
            self.assertIn(ch, glyphs, f"Missing glyph: {ch!r}")
        self.assertGreater(len(build_phi_chancery_kerning()), 80)

    def test_compile_otf_ttf_woff2_binaries(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            res = compile_phi_chancery(Path(tmp))
            self.assertGreaterEqual(res["glyph_count"], 148)
            for key in ("otf", "ttf", "woff2"):
                self.assertTrue(res[key].is_file())
                self.assertGreater(res[key].stat().st_size, 10_000)

            ttf = TTFont(res["ttf"])
            cmap = ttf.getBestCmap()
            for ch in ("А", "Я", "Ё", "а", "д", "я", "ё", "K", "a", "d", "0", "9", "φ"):
                self.assertIn(ord(ch), cmap)
            self.assertIn("kern", ttf)
            self.assertGreater(len(ttf["kern"].kernTables[0].kernTable), 80)
            ttf.close()

            otf = TTFont(res["otf"])
            self.assertIn("CFF ", otf)
            otf.close()


if __name__ == "__main__":
    unittest.main()
