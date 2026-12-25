"""Verification tests for Golden Ratio identities, stroke engines, and SVG export."""

from __future__ import annotations

import math
import re
import tempfile
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET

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
            # Validate every generated SVG parses cleanly as XML
            svgs = list((root / "svgs").rglob("*.svg"))
            self.assertEqual(len(svgs), 54)
            for svg_file in svgs:
                tree = ET.parse(svg_file)
                self.assertTrue(tree.getroot().tag.endswith("svg"))


if __name__ == "__main__":
    unittest.main()
