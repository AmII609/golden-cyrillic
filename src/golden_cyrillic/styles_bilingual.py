"""
Bilingual Latin + Cyrillic Calligraphic Systems (Styles 01–06).

Every style implements harmonized uppercase + lowercase glyphs for both scripts
(Latin: K, a, d, o, r, i, e | Cyrillic: К, а, д, о, у, р, и), enabling side-by-side
wordmark comparison (`Kadoorie` / `Кадури`) and live playground composition
(e.g., `road`, `door`, `dear`, `idea`, `radio`, `род`, `дар`, `орда`, `удар`, `ода`).

Styles:
  01 · Humanist Broad-Nib          (nib 31.7°, contrast φ³)
  02 · Pointed Pen Copperplate     (slant 13.3°, contrast φ⁴)
  03 · Expressive Neo-Brush        (slant 8.3°, contrast φ² + lifted tips)
  04 · Chancery Italic             (nib 38.2°, slant 8.3°, contrast φ³·⁵, x-height H/φ¹·⁵)
  05 · Delicate Spencerian Script  (slant 20.9°, contrast φ⁴·⁵, connected ligatures)
  06 · Jewel Swash Display Serif   (upright 0°, contrast φ⁴, Optima waists & K/К swash)
"""

from __future__ import annotations

import math
from typing import Callable, Dict, List

from .math_phi import (
    ANGLE_BROAD_DEG,
    ANGLE_CHANCERY_DEG,
    BASELINE,
    CAP,
    CAP_TOP,
    DESC_MINI,
    DOT_Y_STD,
    INV_PHI2,
    LOWER_SCALE,
    OV_X,
    OV_XC,
    OV_XD,
    PHI,
    SLANT_BRUSH_DEG,
    SLANT_CHANCERY_DEG,
    SLANT_POINTED_DEG,
    SLANT_SPENCER_DEG,
    X_CHANCERY,
    X_DISP,
    X_HEIGHT,
    Y_DESC_C,
    Y_DESC_D_LOW,
    Y_DESC_FULL,
    Y_DESC_MINI,
    Y_X,
    Y_X_MID,
    Y_XC,
    Y_XC_MID,
    Y_XD,
    Y_XD_MID,
    Cubic,
    Point,
    line_to_cubic,
    slant_point,
    slant_segments,
)
from .strokes import (
    broad_nib_oval,
    broad_nib_stroke,
    brush_taper,
    flared_stem,
    oval_terminal,
    razor_serif,
    smooth_swell,
    variable_stroke,
)

GlyphSpec = Dict[str, object]


# ---------------------------------------------------------------------------
# 01 · Humanist Broad-Nib
# ---------------------------------------------------------------------------
def build_bilingual_broad_nib() -> dict:
    nib_w = CAP / (PHI ** 4) * 0.86
    nib_h = nib_w / (PHI ** 3)
    lw = nib_w * LOWER_SCALE
    lh = lw / (PHI ** 3)
    ang = ANGLE_BROAD_DEG

    def SU(segs: List[Cubic], scale: float = 1.0, scale_fn=None) -> str:
        return broad_nib_stroke(segs, nib_w * scale, nib_h * scale, angle_deg=ang, scale_fn=scale_fn)

    def SL(segs: List[Cubic], scale: float = 1.0, scale_fn=None) -> str:
        return broad_nib_stroke(segs, lw * scale, lh * scale, angle_deg=ang, scale_fn=scale_fn)

    g: Dict[str, GlyphSpec] = {}

    g["K"] = {
        "adv": 300,
        "paths": [
            SU([line_to_cubic((46, CAP_TOP + 8), (46, BASELINE - 4))]),
            SU([line_to_cubic((20, CAP_TOP + 5), (72, CAP_TOP + 5))], scale=0.52),
            SU([line_to_cubic((18, BASELINE - 1), (78, BASELINE - 1))], scale=0.56),
            SU([((244, CAP_TOP + 12), (186, CAP_TOP + 112), (124, Y_X + 62), (56, Y_X + 106))], scale=0.86),
            SU([line_to_cubic((216, CAP_TOP + 7), (266, CAP_TOP + 7))], scale=0.46),
            SU([((120, Y_X + 48), (168, Y_X + 118), (218, BASELINE - 74), (266, BASELINE - 4))], scale=0.98),
            SU([line_to_cubic((236, BASELINE - 1), (294, BASELINE - 1))], scale=0.52),
        ],
    }
    g["К"] = {
        "adv": 296,
        "paths": [
            SU([line_to_cubic((46, CAP_TOP + 8), (46, BASELINE - 4))]),
            SU([line_to_cubic((20, CAP_TOP + 5), (72, CAP_TOP + 5))], scale=0.52),
            SU([line_to_cubic((18, BASELINE - 1), (78, BASELINE - 1))], scale=0.56),
            SU([((244, CAP_TOP + 18), (196, CAP_TOP + 16), (138, Y_X + 64), (56, Y_X + 100))], scale=0.86),
            SU([line_to_cubic((232, CAP_TOP + 16), (262, CAP_TOP + 8))], scale=0.46),
            SU([((124, Y_X + 42), (178, Y_X + 116), (208, BASELINE - 52), (258, BASELINE - 4))], scale=0.98),
            SU([line_to_cubic((232, BASELINE - 1), (288, BASELINE - 1))], scale=0.52),
        ],
    }
    g["a"] = {
        "adv": 212,
        "paths": [
            SL([((40, Y_X + 54), (72, Y_X - 4), (170, Y_X - 2), (172, Y_X + 76)),
                ((172, Y_X + 76), (172, BASELINE - 68), (172, BASELINE - 28), (174, BASELINE - 6))], scale=0.94),
            SL([((174, BASELINE - 6), (186, BASELINE + 2), (198, BASELINE - 2), (208, BASELINE - 14))], scale=0.52),
            SL([((170, Y_X + 124), (118, Y_X + 112), (32, Y_X + 136), (32, BASELINE - 68)),
                ((32, BASELINE - 68), (32, BASELINE - 6), (110, BASELINE + 12), (172, BASELINE - 42))], scale=0.88),
        ],
    }
    g["а"] = {
        "adv": 224,
        "paths": [
            SL([((176, Y_X + 12), (176, Y_X + 86), (176, BASELINE - 64), (178, BASELINE - 6))], scale=0.94),
            SL([((178, BASELINE - 6), (190, BASELINE + 2), (202, BASELINE - 2), (212, BASELINE - 14))], scale=0.52),
            SL([((174, Y_X + 42), (138, Y_X - 6), (32, Y_X + 16), (32, Y_X_MID)),
                ((32, Y_X_MID), (32, BASELINE + 4), (120, BASELINE + 18), (174, BASELINE - 44))], scale=0.90),
        ],
    }
    g["d"] = {
        "adv": 244,
        "paths": [
            SL([((196, CAP_TOP + 6), (196, Y_X - 4), (196, BASELINE - 66), (198, BASELINE - 6))], scale=0.96),
            SL([line_to_cubic((170, CAP_TOP + 4), (210, CAP_TOP + 0))], scale=0.48),
            SL([((198, BASELINE - 6), (210, BASELINE + 2), (222, BASELINE - 2), (232, BASELINE - 14))], scale=0.50),
            SL([((194, Y_X + 42), (146, Y_X - 6), (34, Y_X + 16), (34, Y_X_MID)),
                ((34, Y_X_MID), (34, BASELINE + 4), (128, BASELINE + 16), (194, BASELINE - 44))], scale=0.90),
        ],
    }
    g["o"] = {
        "adv": 244,
        "paths": [broad_nib_oval(122, Y_X_MID, 90, X_HEIGHT / 2.0 + OV_X - lh * 0.65, lw * 0.96, lh * 0.92, angle_deg=ang, stress_deg=-3.0)],
    }
    g["о"] = g["o"]
    g["r"] = {
        "adv": 164,
        "paths": [
            SL([line_to_cubic((48, Y_X + 10), (48, BASELINE - 4))], scale=0.96),
            SL([line_to_cubic((22, Y_X + 10), (62, Y_X + 2))], scale=0.48),
            SL([line_to_cubic((24, BASELINE - 1), (74, BASELINE - 1))], scale=0.52),
            SL([((50, Y_X + 78), (66, Y_X + 24), (104, Y_X - 2), (138, Y_X + 16)),
                ((138, Y_X + 16), (148, Y_X + 22), (150, Y_X + 32), (144, Y_X + 38))], scale=0.86),
        ],
    }
    g["i"] = {
        "adv": 106,
        "paths": [
            SL([line_to_cubic((52, Y_X + 10), (52, BASELINE - 4))], scale=0.96),
            SL([line_to_cubic((26, Y_X + 10), (62, Y_X + 2))], scale=0.48),
            SL([line_to_cubic((28, BASELINE - 1), (78, BASELINE - 1))], scale=0.52),
            SL([line_to_cubic((46, DOT_Y_STD - 12), (58, DOT_Y_STD + 12))], scale=0.92),
        ],
    }
    g["e"] = {
        "adv": 226,
        "paths": [
            SL([((194, Y_X + 114), (194, Y_X + 16), (142, Y_X - 2), (114, Y_X)),
                ((114, Y_X), (62, Y_X + 2), (32, Y_X + 58), (32, Y_X_MID + 2)),
                ((32, Y_X_MID + 2), (32, BASELINE - 10), (74, BASELINE + 6), (124, BASELINE + 4)),
                ((124, BASELINE + 4), (156, BASELINE + 2), (182, BASELINE - 16), (198, BASELINE - 38))], scale=0.90),
            SL([line_to_cubic((36, Y_X + 116), (192, Y_X + 102))], scale=0.68),
        ],
    }
    g["д"] = {
        "adv": 258,
        "paths": [
            SL([line_to_cubic((54, Y_X + 8), (198, Y_X + 8))], scale=0.72),
            SL([((72, Y_X + 10), (68, Y_X + 112), (56, BASELINE - 72), (42, BASELINE - 8))], scale=0.88),
            SL([line_to_cubic((182, Y_X + 10), (182, BASELINE - 8))], scale=0.94),
            SL([line_to_cubic((22, BASELINE - 6), (228, BASELINE - 6))], scale=0.76),
            SL([((34, BASELINE - 6), (30, BASELINE + DESC_MINI * 0.50), (24, BASELINE + DESC_MINI * 0.85), (16, Y_DESC_MINI))],
               scale=0.82, scale_fn=lambda u: 1.0 - 0.35 * (u ** 1.3)),
            SL([((218, BASELINE - 6), (218, BASELINE + DESC_MINI * 0.50), (214, BASELINE + DESC_MINI * 0.85), (208, Y_DESC_MINI))],
               scale=0.84, scale_fn=lambda u: 1.0 - 0.35 * (u ** 1.3)),
        ],
    }
    g["у"] = {
        "adv": 222,
        "paths": [
            SL([((36, Y_X + 10), (62, Y_X + 86), (92, BASELINE - 90), (112, BASELINE - 14))], scale=0.90),
            SL([line_to_cubic((14, Y_X + 6), (62, Y_X + 6))], scale=0.46),
            SL([((186, Y_X + 10), (154, Y_X + 102), (112, BASELINE + 20), (74, Y_DESC_FULL - 14)),
                ((74, Y_DESC_FULL - 14), (58, Y_DESC_FULL + 4), (36, Y_DESC_FULL + 2), (24, Y_DESC_FULL - 14))], scale=0.88),
            SL([line_to_cubic((164, Y_X + 6), (208, Y_X + 6))], scale=0.46),
        ],
    }
    g["р"] = {
        "adv": 244,
        "paths": [
            SL([line_to_cubic((48, Y_X + 10), (48, Y_DESC_FULL - 6))], scale=0.96),
            SL([line_to_cubic((22, Y_X + 10), (62, Y_X + 2))], scale=0.48),
            SL([line_to_cubic((20, Y_DESC_FULL - 2), (76, Y_DESC_FULL - 2))], scale=0.52),
            SL([((52, Y_X + 42), (102, Y_X - 6), (210, Y_X + 18), (210, Y_X_MID)),
                ((210, Y_X_MID), (210, BASELINE + 4), (116, BASELINE + 16), (52, BASELINE - 44))], scale=0.90),
        ],
    }
    g["и"] = {
        "adv": 250,
        "paths": [
            SL([line_to_cubic((50, Y_X + 10), (50, BASELINE - 4))], scale=0.94),
            SL([line_to_cubic((26, Y_X + 10), (76, Y_X + 10))], scale=0.46),
            SL([line_to_cubic((24, BASELINE - 1), (74, BASELINE - 1))], scale=0.48),
            SL([line_to_cubic((54, BASELINE - 14), (192, Y_X + 14))], scale=0.84),
            SL([line_to_cubic((196, Y_X + 10), (196, BASELINE - 4))], scale=0.96),
            SL([line_to_cubic((170, Y_X + 10), (222, Y_X + 10))], scale=0.46),
            SL([line_to_cubic((172, BASELINE - 1), (222, BASELINE - 1))], scale=0.50),
        ],
    }

    return {
        "id": "broad-nib",
        "num": "01",
        "group": "foundations",
        "title": "Ширококонечное перо",
        "title_en": "Humanist Broad-Nib",
        "subtitle": "Гуманистический каллиграфический · перо 31.7° · φ³",
        "desc": "Классика ренессансного письма: двухэтажная латинская a, архитектурная прямая д, чёткий угол пера atan(1/φ) = 31.7° и благородный контраст 4.24:1.",
        "contrast": f"φ³ ≈ {PHI**3:.2f}:1",
        "angle_label": f"перо {ang:.1f}°",
        "x_y": Y_X,
        "desc_y": Y_DESC_FULL,
        "x_lbl": "1/φ",
        "desc_lbl": "−1/φ³",
        "glyphs": g,
        "kern": {
            ("K", "a"): -12, ("a", "d"): 4, ("d", "o"): 4, ("o", "o"): 8, ("o", "r"): 6, ("r", "i"): 0, ("i", "e"): 4,
            ("К", "а"): -14, ("а", "д"): 12, ("д", "у"): 4, ("у", "р"): 6, ("р", "и"): 8,
        },
    }


# ---------------------------------------------------------------------------
# 02 · Pointed Pen Copperplate
# ---------------------------------------------------------------------------
def build_bilingual_pointed_pen() -> dict:
    t_thin = 7.4
    t_thick = t_thin * (PHI ** 4)
    lt_thin = t_thin * 0.90
    lt_thick = t_thick * LOWER_SCALE
    slant = SLANT_POINTED_DEG

    def V(segs: List[Cubic], w_fn: Callable[[float], float]) -> str:
        return variable_stroke(slant_segments(segs, slant), w_fn, cap_start="round", cap_end="round")

    def P(pt: Point) -> Point:
        return slant_point(pt, slant)

    def pp_oval(cx: float, cy: float, rx: float, ry: float, shade_scale: float = 0.86) -> List[str]:
        l_arc = [
            ((cx + 2, cy - ry), (cx - rx * 0.90, cy - ry), (cx - rx, cy - ry * 0.56), (cx - rx, cy)),
            ((cx - rx, cy), (cx - rx, cy + ry * 0.56), (cx - rx * 0.90, cy + ry), (cx + 2, cy + ry)),
        ]
        r_arc = [
            ((cx + 2, cy - ry), (cx + rx * 0.88, cy - ry), (cx + rx, cy - ry * 0.56), (cx + rx, cy)),
            ((cx + rx, cy), (cx + rx, cy + ry * 0.56), (cx + rx * 0.88, cy + ry), (cx + 2, cy + ry)),
        ]
        return [
            V(l_arc, smooth_swell(lt_thin, lt_thick * shade_scale, peak=0.50, power_in=0.95, power_out=0.95)),
            V(r_arc, smooth_swell(lt_thin, lt_thin * 1.55, peak=0.50, power_in=1.1, power_out=1.1)),
        ]

    g: Dict[str, GlyphSpec] = {}

    k_paths = [
        V([((32, CAP_TOP + 34), (48, CAP_TOP - 8), (82, CAP_TOP + 4), (82, CAP_TOP + 42)),
           ((82, CAP_TOP + 42), (80, CAP_TOP + 160), (80, BASELINE - 120), (80, BASELINE - 6))],
          smooth_swell(t_thin, t_thick, peak=0.56, power_in=0.78, power_out=1.0)),
        V([((80, BASELINE - 6), (62, BASELINE + 16), (34, BASELINE + 4), (24, BASELINE - 20))],
          lambda u: t_thin * (1.0 - 0.1 * u)),
        V([((266, CAP_TOP + 22), (248, CAP_TOP - 8), (218, CAP_TOP + 8), (196, CAP_TOP + 52)),
           ((196, CAP_TOP + 52), (168, CAP_TOP + 108), (128, Y_X + 72), (84, Y_X + 100))],
          smooth_swell(t_thin * 0.85, t_thin * 1.9, peak=0.45, power_in=1.1, power_out=1.1)),
        oval_terminal(*P((266, CAP_TOP + 22)), t_thin * 1.25, -18.0),
        V([((122, Y_X + 68), (164, Y_X + 124), (206, BASELINE - 72), (240, BASELINE - 8)),
           ((240, BASELINE - 8), (254, BASELINE + 16), (278, BASELINE + 6), (294, BASELINE - 26))],
          smooth_swell(t_thin, t_thick * 0.80, peak=0.38, power_in=0.88, power_out=1.22)),
    ]
    g["K"] = {"adv": 304, "paths": k_paths}
    g["К"] = {
        "adv": 300,
        "paths": [
            k_paths[0],
            k_paths[1],
            V([((262, CAP_TOP + 34), (246, CAP_TOP - 4), (212, CAP_TOP + 2), (186, CAP_TOP + 48)),
               ((186, CAP_TOP + 48), (156, CAP_TOP + 100), (126, Y_X + 66), (84, Y_X + 96))],
              smooth_swell(t_thin * 0.85, t_thin * 1.9, peak=0.45, power_in=1.1, power_out=1.1)),
            oval_terminal(*P((262, CAP_TOP + 34)), t_thin * 1.25, -12.0),
            V([((128, Y_X + 58), (174, Y_X + 116), (196, BASELINE - 56), (234, BASELINE - 6)),
               ((234, BASELINE - 6), (250, BASELINE + 16), (276, BASELINE + 4), (292, BASELINE - 28))],
              smooth_swell(t_thin, t_thick * 0.78, peak=0.38, power_in=0.88, power_out=1.22)),
        ],
    }
    a_paths = pp_oval(104, Y_X_MID, 72, X_HEIGHT / 2.0 + OV_X - 3, shade_scale=0.80) + [
        V([((178, Y_X + 6), (178, Y_X + 94), (176, BASELINE - 68), (180, BASELINE - 6)),
           ((180, BASELINE - 6), (188, BASELINE + 12), (206, BASELINE + 2), (222, BASELINE - 28))],
          smooth_swell(lt_thin, lt_thick * 0.90, peak=0.38, power_in=0.80, power_out=1.22)),
    ]
    g["a"] = {"adv": 220, "paths": a_paths}
    g["а"] = {"adv": 220, "paths": a_paths}
    g["d"] = {
        "adv": 228,
        "paths": pp_oval(104, Y_X_MID, 72, X_HEIGHT / 2.0 + OV_X - 3, shade_scale=0.80) + [
            V([((182, CAP_TOP + 8), (180, Y_X - 18), (178, BASELINE - 80), (180, BASELINE - 6)),
               ((180, BASELINE - 6), (188, BASELINE + 12), (208, BASELINE + 2), (224, BASELINE - 30))],
              smooth_swell(lt_thin, lt_thick * 0.94, peak=0.45, power_in=0.72, power_out=1.18)),
        ],
    }
    g["o"] = {
        "adv": 212,
        "paths": pp_oval(106, Y_X_MID, 76, X_HEIGHT / 2.0 + OV_X - 3, shade_scale=0.86) + [
            V([((172, Y_X + 26), (186, Y_X + 34), (198, Y_X + 26), (206, Y_X + 12))], lambda u: lt_thin * 0.92),
        ],
    }
    g["о"] = g["o"]
    g["r"] = {
        "adv": 152,
        "paths": [
            V([((46, Y_X + 10), (46, Y_X + 94), (44, BASELINE - 70), (46, BASELINE - 4)),
               ((46, BASELINE - 4), (56, BASELINE + 12), (76, BASELINE + 2), (88, BASELINE - 22))],
              smooth_swell(lt_thin, lt_thick * 0.90, peak=0.42, power_in=0.78, power_out=1.2)),
            V([((48, Y_X + 86), (62, Y_X + 22), (96, Y_X - 6), (130, Y_X + 16))],
              smooth_swell(lt_thin * 0.85, lt_thin * 1.9, peak=0.60, power_in=1.1, power_out=1.1)),
            oval_terminal(*P((132, Y_X + 18)), lt_thin * 1.32, -10.0),
        ],
    }
    g["i"] = {
        "adv": 102,
        "paths": [
            V([((44, Y_X + 10), (44, Y_X + 96), (44, BASELINE - 72), (46, BASELINE - 4)),
               ((46, BASELINE - 4), (56, BASELINE + 12), (78, BASELINE + 2), (94, BASELINE - 26))],
              smooth_swell(lt_thin, lt_thick * 0.90, peak=0.40, power_in=0.76, power_out=1.2)),
            oval_terminal(*P((48, DOT_Y_STD)), lt_thin * 1.88, -22.0),
        ],
    }
    g["e"] = {
        "adv": 200,
        "paths": [
            V([((38, Y_X_MID + 2), (94, Y_X_MID - 6), (164, Y_X + 44), (162, Y_X + 14)),
               ((162, Y_X + 14), (156, Y_X - 10), (102, Y_X - 10), (62, Y_X + 34)),
               ((62, Y_X + 34), (30, Y_X + 74), (32, BASELINE - 14), (92, BASELINE + 4)),
               ((92, BASELINE + 4), (138, BASELINE + 12), (176, BASELINE - 14), (192, BASELINE - 46))],
              lambda u: (
                  lt_thin * 0.95 if u < 0.34 else
                  lt_thin * 0.95 + (lt_thick * 0.78 - lt_thin * 0.95) * math.sin(min(1.0, (u - 0.34) / 0.42) * math.pi)
                  if u < 0.76 else lt_thin * 0.92
              )),
        ],
    }
    g["д"] = {
        "adv": 222,
        "paths": pp_oval(104, Y_X_MID, 72, X_HEIGHT / 2.0 + OV_X - 3, shade_scale=0.80) + [
            V([((178, Y_X + 6), (178, Y_X + 110), (178, BASELINE + 28), (158, Y_DESC_FULL - 6)),
               ((158, Y_DESC_FULL - 6), (136, Y_DESC_FULL + 18), (94, Y_DESC_FULL + 14), (78, Y_DESC_FULL - 18)),
               ((78, Y_DESC_FULL - 18), (62, Y_DESC_FULL - 52), (124, BASELINE + 16), (206, BASELINE - 28))],
              smooth_swell(lt_thin, lt_thick * 0.86, peak=0.34, power_in=0.78, power_out=1.22)),
        ],
    }
    g["у"] = {
        "adv": 214,
        "paths": [
            V([((34, Y_X + 8), (34, Y_X + 118), (44, BASELINE - 4), (96, BASELINE + 2)),
               ((96, BASELINE + 2), (138, BASELINE + 6), (168, Y_X + 98), (176, Y_X + 10))],
              smooth_swell(lt_thin, lt_thick * 0.78, peak=0.32, power_in=0.75, power_out=1.22)),
            V([((176, Y_X + 10), (176, Y_X + 118), (176, BASELINE + 28), (154, Y_DESC_FULL - 6)),
               ((154, Y_DESC_FULL - 6), (132, Y_DESC_FULL + 18), (88, Y_DESC_FULL + 12), (76, Y_DESC_FULL - 20)),
               ((76, Y_DESC_FULL - 20), (62, Y_DESC_FULL - 54), (124, BASELINE + 16), (202, BASELINE - 26))],
              smooth_swell(lt_thin, lt_thick * 0.86, peak=0.34, power_in=0.76, power_out=1.22)),
        ],
    }
    g["р"] = {
        "adv": 224,
        "paths": [
            V([((46, Y_X + 10), (46, Y_X + 118), (44, BASELINE + 26), (44, Y_DESC_FULL - 4))],
              smooth_swell(lt_thin, lt_thick * 0.92, peak=0.45, power_in=0.75, power_out=1.1)),
            V([((44, Y_DESC_FULL - 4), (32, Y_DESC_FULL + 14), (10, Y_DESC_FULL + 4), (2, Y_DESC_FULL - 18))],
              lambda u: lt_thin * 0.90),
            *pp_oval(122, Y_X_MID, 72, X_HEIGHT / 2.0 + OV_X - 3, shade_scale=0.80),
        ],
    }
    g["и"] = {
        "adv": 224,
        "paths": [
            V([((46, Y_X + 10), (46, Y_X + 102), (44, BASELINE - 68), (46, BASELINE - 6))],
              smooth_swell(lt_thin, lt_thick * 0.88, peak=0.45, power_in=0.78, power_out=1.08)),
            V([((46, BASELINE - 6), (96, Y_X_MID + 14), (144, Y_X + 78), (178, Y_X + 10))],
              lambda u: lt_thin * (0.92 + 0.14 * math.sin(u * math.pi))),
            V([((178, Y_X + 10), (178, Y_X + 102), (176, BASELINE - 68), (178, BASELINE - 6)),
               ((178, BASELINE - 6), (188, BASELINE + 12), (208, BASELINE + 2), (224, BASELINE - 28))],
              smooth_swell(lt_thin, lt_thick * 0.88, peak=0.40, power_in=0.78, power_out=1.2)),
        ],
    }

    return {
        "id": "pointed-pen",
        "num": "02",
        "group": "foundations",
        "title": "Остроконечное перо",
        "title_en": "Pointed Pen Copperplate",
        "subtitle": "Копперплейт · наклон 13.3° · φ⁴",
        "desc": "Чувственный высокий контраст 6.85:1, наклон atan(1/φ³) = 13.3°, классические петли на нижних выносных д и у и воздушные волосяные переходы.",
        "contrast": f"φ⁴ ≈ {PHI**4:.2f}:1",
        "angle_label": f"наклон {slant:.1f}°",
        "x_y": Y_X,
        "desc_y": Y_DESC_FULL,
        "x_lbl": "1/φ",
        "desc_lbl": "−1/φ³",
        "glyphs": g,
        "kern": {
            ("K", "a"): -4, ("a", "d"): -4, ("d", "o"): -4, ("o", "o"): 4, ("o", "r"): 2, ("r", "i"): 6, ("i", "e"): 4,
            ("К", "а"): -2, ("а", "д"): -4, ("д", "у"): 22, ("у", "р"): 10, ("р", "и"): 10,
        },
    }


# ---------------------------------------------------------------------------
# 03 · Expressive Neo-Brush
# ---------------------------------------------------------------------------
def build_bilingual_brush() -> dict:
    t_thin = 22.0
    t_thick = t_thin * (PHI ** 2)
    lt_thin = t_thin * LOWER_SCALE
    lt_thick = t_thick * LOWER_SCALE
    slant = SLANT_BRUSH_DEG

    def B(segs: List[Cubic], w_fn: Callable[[float], float], cap_s="round", cap_e="point", ext_s=10.0, ext_e=18.0) -> str:
        return variable_stroke(
            slant_segments(segs, slant), w_fn,
            cap_start=cap_s, cap_end=cap_e,
            sharp_start_len=ext_s, sharp_end_len=ext_e,
        )

    def brush_oval(cx: float, cy: float, rx: float, ry: float, open_flick: bool = True) -> str:
        segs = [
            ((cx + 22, cy - ry + 12), (cx - rx * 0.54, cy - ry - 6), (cx - rx, cy - ry * 0.54), (cx - rx, cy + 4)),
            ((cx - rx, cy + 4), (cx - rx, cy + ry * 0.60), (cx - rx * 0.56, cy + ry + 6), (cx + 8, cy + ry)),
            ((cx + 8, cy + ry), (cx + rx * 0.80, cy + ry - 4), (cx + rx, cy + ry * 0.44), (cx + rx, cy - 8)),
            ((cx + rx, cy - 8), (cx + rx, cy - ry * 0.56), (cx + rx * 0.54, cy - ry - 6), (cx - 10 if open_flick else cx + 18, cy - ry + 8)),
        ]

        def o_w(u: float) -> float:
            if u < 0.08:
                return 12.0 + (lt_thick * 0.88 - 12.0) * math.sin(u / 0.08 * math.pi / 2.0)
            if u < 0.48:
                return lt_thick * (0.88 - 0.14 * (u - 0.08) / 0.40)
            if u < 0.72:
                s = (u - 0.48) / 0.24
                return lt_thick * 0.74 + (lt_thin * 1.1 - lt_thick * 0.74) * (0.5 - 0.5 * math.cos(s * math.pi))
            if u < 0.90:
                s = (u - 0.72) / 0.18
                return lt_thin * 1.1 + (lt_thin * 1.38 - lt_thin * 1.1) * math.sin(s * math.pi * 0.8)
            return 5.5 + (lt_thin * 1.25 - 5.5) * max(0.0, (1.0 - u) / 0.10) ** 1.3

        return B(segs, o_w, cap_s="point", cap_e="point", ext_s=10.0, ext_e=14.0)

    g: Dict[str, GlyphSpec] = {}
    k_stem = B([((50, CAP_TOP + 6), (52, CAP_TOP + 160), (48, BASELINE - 120), (50, BASELINE - 4))],
               brush_taper(24.0, t_thick * 0.98, 11.0, peak_at=0.22, sustain=0.44, ease_out=1.35))
    g["K"] = {
        "adv": 292,
        "paths": [
            k_stem,
            B([((252, CAP_TOP + 8), (192, CAP_TOP + 98), (126, Y_X + 66), (62, Y_X + 104))],
              brush_taper(14.0, t_thick * 0.62, 6.0, peak_at=0.26, sustain=0.32, ease_out=1.4), cap_s="point", ext_s=14.0, ext_e=12.0),
            B([((122, Y_X + 46), (174, Y_X + 114), (218, BASELINE - 72), (268, BASELINE + 2))],
              brush_taper(32.0, t_thick * 0.92, 5.5, peak_at=0.22, sustain=0.30, ease_out=1.5), ext_e=22.0),
        ],
    }
    g["К"] = {
        "adv": 288,
        "paths": [
            k_stem,
            B([((248, CAP_TOP + 18), (196, CAP_TOP + 10), (132, Y_X + 68), (62, Y_X + 102))],
              brush_taper(12.0, t_thick * 0.60, 6.0, peak_at=0.26, sustain=0.32, ease_out=1.4), cap_s="point", ext_s=14.0, ext_e=12.0),
            B([((124, Y_X + 42), (178, Y_X + 110), (208, BASELINE - 46), (260, BASELINE + 4))],
              brush_taper(32.0, t_thick * 0.90, 5.5, peak_at=0.22, sustain=0.30, ease_out=1.5), ext_e=22.0),
        ],
    }
    ba_paths = [
        brush_oval(104, Y_X_MID, 72, X_HEIGHT / 2.0 + OV_X - 8, open_flick=False),
        B([((178, Y_X + 10), (176, Y_X + 94), (176, BASELINE - 68), (182, BASELINE - 2))],
          brush_taper(20.0, lt_thick * 0.90, 6.5, peak_at=0.22, sustain=0.38, ease_out=1.4), ext_e=16.0),
    ]
    g["a"] = {"adv": 222, "paths": ba_paths}
    g["а"] = {"adv": 222, "paths": ba_paths}
    g["d"] = {
        "adv": 230,
        "paths": [
            brush_oval(104, Y_X_MID, 72, X_HEIGHT / 2.0 + OV_X - 8, open_flick=False),
            B([((182, CAP_TOP + 8), (178, Y_X - 18), (176, BASELINE - 76), (184, BASELINE - 2))],
              brush_taper(20.0, lt_thick * 0.96, 6.5, peak_at=0.22, sustain=0.44, ease_out=1.4), ext_e=16.0),
        ],
    }
    g["o"] = {"adv": 222, "paths": [brush_oval(111, Y_X_MID, 76, X_HEIGHT / 2.0 + OV_X - 8, open_flick=True)]}
    g["о"] = g["o"]
    g["r"] = {
        "adv": 156,
        "paths": [
            B([((48, Y_X + 8), (48, Y_X + 94), (46, BASELINE - 70), (50, BASELINE - 4))],
              brush_taper(22.0, lt_thick * 0.94, 9.0, peak_at=0.24, sustain=0.40, ease_out=1.35), ext_e=10.0),
            B([((50, Y_X + 82), (66, Y_X + 20), (104, Y_X - 6), (144, Y_X + 18))],
              brush_taper(16.0, lt_thick * 0.62, 5.0, peak_at=0.30, sustain=0.24, ease_out=1.4), ext_e=16.0),
        ],
    }
    g["i"] = {
        "adv": 108,
        "paths": [
            B([((50, Y_X + 8), (50, Y_X + 96), (48, BASELINE - 72), (52, BASELINE - 2))],
              brush_taper(22.0, lt_thick * 0.92, 8.0, peak_at=0.24, sustain=0.40, ease_out=1.35), ext_e=14.0),
            B([((40, DOT_Y_STD + 7), (50, DOT_Y_STD - 1), (62, DOT_Y_STD - 10), (72, DOT_Y_STD - 15))],
              brush_taper(22.0, 34.0, 9.0, peak_at=0.28, sustain=0.24, ease_out=1.3), cap_s="round", ext_e=10.0),
        ],
    }
    g["e"] = {
        "adv": 212,
        "paths": [
            B([((38, Y_X_MID + 2), (100, Y_X_MID - 8), (170, Y_X + 52), (168, Y_X + 18)),
               ((168, Y_X + 18), (160, Y_X - 10), (104, Y_X - 12), (64, Y_X + 34)),
               ((64, Y_X + 34), (32, Y_X + 74), (34, BASELINE - 14), (96, BASELINE + 4)),
               ((96, BASELINE + 4), (144, BASELINE + 10), (180, BASELINE - 14), (196, BASELINE - 38))],
              lambda u: (
                  18.0 if u < 0.16 else
                  lt_thin * 1.05 if u < 0.36 else
                  lt_thin * 1.05 + (lt_thick * 0.78 - lt_thin * 1.05) * (math.sin(min(1.0, (u - 0.36) / 0.44) * math.pi) ** 0.9)
                  if u < 0.80 else max(6.0, lt_thin * (1.0 - (u - 0.80) / 0.20 * 0.72))
              ), cap_s="round", cap_e="point", ext_e=16.0),
        ],
    }
    g["д"] = {
        "adv": 228,
        "paths": [
            brush_oval(104, Y_X_MID, 72, X_HEIGHT / 2.0 + OV_X - 8, open_flick=False),
            B([((178, Y_X + 10), (178, Y_X + 112), (180, BASELINE + 28), (154, Y_DESC_FULL - 6)),
               ((154, Y_DESC_FULL - 6), (128, Y_DESC_FULL + 18), (78, Y_DESC_FULL + 6), (48, Y_DESC_FULL - 28))],
              brush_taper(20.0, lt_thick * 0.88, 5.0, peak_at=0.22, sustain=0.34, ease_out=1.5), ext_e=22.0),
        ],
    }
    g["у"] = {
        "adv": 222,
        "paths": [
            B([((36, Y_X + 8), (38, Y_X + 114), (48, BASELINE - 6), (102, BASELINE + 2)),
               ((102, BASELINE + 2), (144, BASELINE + 6), (168, Y_X + 94), (176, Y_X + 10))],
              brush_taper(24.0, lt_thick * 0.82, 16.0, peak_at=0.18, sustain=0.28, ease_out=1.3), cap_e="round"),
            B([((178, Y_X + 10), (176, Y_X + 116), (174, BASELINE + 28), (138, Y_DESC_FULL - 8)),
               ((138, Y_DESC_FULL - 8), (112, Y_DESC_FULL + 12), (66, Y_DESC_FULL + 8), (36, Y_DESC_FULL - 18))],
              brush_taper(24.0, lt_thick * 0.90, 4.5, peak_at=0.20, sustain=0.36, ease_out=1.5), ext_e=22.0),
        ],
    }
    g["р"] = {
        "adv": 230,
        "paths": [
            B([((48, Y_X + 8), (48, Y_X + 116), (46, BASELINE + 20), (48, Y_DESC_FULL - 14))],
              brush_taper(22.0, lt_thick * 0.96, 6.0, peak_at=0.18, sustain=0.46, ease_out=1.45), ext_e=10.0),
            brush_oval(122, Y_X_MID, 72, X_HEIGHT / 2.0 + OV_X - 8, open_flick=False),
        ],
    }
    g["и"] = {
        "adv": 236,
        "paths": [
            B([((48, Y_X + 8), (48, Y_X + 96), (46, BASELINE - 68), (50, BASELINE - 2))],
              brush_taper(22.0, lt_thick * 0.88, 12.0, peak_at=0.22, sustain=0.38, ease_out=1.3), cap_e="round"),
            B([((50, BASELINE - 8), (96, Y_X_MID + 14), (144, Y_X + 76), (180, Y_X + 10))],
              brush_taper(14.0, lt_thick * 0.44, 14.0, peak_at=0.42, sustain=0.16, ease_out=1.2), cap_s="round", cap_e="round"),
            B([((182, Y_X + 10), (182, Y_X + 96), (180, BASELINE - 68), (186, BASELINE - 2))],
              brush_taper(22.0, lt_thick * 0.94, 7.0, peak_at=0.22, sustain=0.38, ease_out=1.4), ext_e=16.0),
        ],
    }

    return {
        "id": "brush",
        "num": "03",
        "group": "foundations",
        "title": "Широкая кисть",
        "title_en": "Expressive Neo-Brush",
        "subtitle": "Нео-каллиграфия · наклон 8.3° · φ²",
        "desc": "Динамичная живая кисть: тёплый контраст тела φ² (2.62:1), кинетические незамкнутые овалы и острые сходы ворса на отрыве.",
        "contrast": f"φ² ≈ {PHI**2:.2f}:1",
        "angle_label": f"наклон {slant:.1f}°",
        "x_y": Y_X,
        "desc_y": Y_DESC_FULL,
        "x_lbl": "1/φ",
        "desc_lbl": "−1/φ³",
        "glyphs": g,
        "kern": {
            ("K", "a"): -10, ("a", "d"): 4, ("d", "o"): 4, ("o", "o"): 10, ("o", "r"): 6, ("r", "i"): 10, ("i", "e"): 0,
            ("К", "а"): -8, ("а", "д"): 6, ("д", "у"): 14, ("у", "р"): 10, ("р", "и"): 12,
        },
    }


# ---------------------------------------------------------------------------
# 04 · Chancery Italic (Arrighi / Zapf spirit)
# ---------------------------------------------------------------------------
def build_bilingual_chancery() -> dict:
    nib_w = 43.0
    nib_h = nib_w / (PHI ** 3.5)
    lw = nib_w * LOWER_SCALE
    lh = lw / (PHI ** 3.5)
    ang = ANGLE_CHANCERY_DEG
    slant = SLANT_CHANCERY_DEG

    def SU(segs: List[Cubic], scale: float = 1.0) -> str:
        return broad_nib_stroke(slant_segments(segs, slant), nib_w * scale, nib_h * scale, angle_deg=ang)

    def SL(segs: List[Cubic], scale: float = 1.0) -> str:
        return broad_nib_stroke(slant_segments(segs, slant), lw * scale, lh * scale, angle_deg=ang)

    def almond_oval(cx: float, cy: float, rx: float, ry: float, scale: float = 0.94) -> List[str]:
        return [
            SL([((cx + rx * 0.24, cy - ry), (cx - rx * 0.44, cy - ry * 0.96), (cx - rx, cy - ry * 0.34), (cx - rx, cy + ry * 0.08)),
                ((cx - rx, cy + ry * 0.08), (cx - rx, cy + ry * 0.72), (cx - rx * 0.44, cy + ry * 1.04), (cx - rx * 0.08, cy + ry))], scale=scale),
            SL([((cx - rx * 0.08, cy + ry), (cx + rx * 0.46, cy + ry * 0.94), (cx + rx, cy + ry * 0.32), (cx + rx, cy - ry * 0.08)),
                ((cx + rx, cy - ry * 0.08), (cx + rx, cy - ry * 0.74), (cx + rx * 0.54, cy - ry * 1.02), (cx + rx * 0.24, cy - ry))], scale=scale),
        ]

    g: Dict[str, GlyphSpec] = {}
    dot_y = Y_XC - X_CHANCERY * INV_PHI2 * 0.68

    k_stem = [
        SU([((12, CAP_TOP + 22), (32, CAP_TOP - 8), (54, CAP_TOP - 2), (56, CAP_TOP + 24)),
            ((56, CAP_TOP + 24), (56, CAP_TOP + 150), (56, BASELINE - 110), (56, BASELINE - 4))], scale=1.0),
        SU([((30, BASELINE + 2), (46, BASELINE - 2), (66, BASELINE - 2), (82, BASELINE - 8))], scale=0.52),
    ]
    g["K"] = {
        "adv": 266,
        "paths": k_stem + [
            SU([((246, CAP_TOP + 20), (226, CAP_TOP - 8), (190, CAP_TOP + 12), (156, CAP_TOP + 76)),
                ((156, CAP_TOP + 76), (124, CAP_TOP + 138), (90, Y_XC + 16), (58, Y_XC + 44))], scale=0.84),
            SU([((108, Y_XC + 2), (146, Y_XC + 64), (192, BASELINE - 54), (242, BASELINE - 2)),
                ((242, BASELINE - 2), (258, BASELINE + 10), (274, BASELINE + 4), (284, BASELINE - 12))], scale=0.96),
        ],
    }
    g["К"] = {
        "adv": 262,
        "paths": k_stem + [
            SU([((238, CAP_TOP + 28), (218, CAP_TOP - 6), (180, CAP_TOP + 6), (148, CAP_TOP + 70)),
                ((148, CAP_TOP + 70), (118, CAP_TOP + 132), (88, Y_XC + 16), (58, Y_XC + 42))], scale=0.84),
            SU([((110, Y_XC - 2), (154, Y_XC + 66), (186, BASELINE - 38), (236, BASELINE - 2)),
                ((236, BASELINE - 2), (252, BASELINE + 10), (268, BASELINE + 4), (278, BASELINE - 12))], scale=0.96),
        ],
    }
    ca_paths = almond_oval(82, Y_XC_MID, 54, X_CHANCERY / 2.0 + OV_XC - 4, scale=0.90) + [
        SL([((138, Y_XC + 8), (138, Y_XC + 80), (136, BASELINE - 50), (138, BASELINE - 4)),
            ((138, BASELINE - 4), (146, BASELINE + 6), (160, BASELINE + 2), (174, BASELINE - 16))], scale=0.94),
    ]
    g["a"] = {"adv": 166, "paths": ca_paths}
    g["а"] = {"adv": 166, "paths": ca_paths}
    g["d"] = {
        "adv": 172,
        "paths": almond_oval(82, Y_XC_MID, 54, X_CHANCERY / 2.0 + OV_XC - 4, scale=0.90) + [
            SL([((178, CAP_TOP + 10), (158, CAP_TOP - 6), (140, CAP_TOP + 8), (140, CAP_TOP + 40)),
                ((140, CAP_TOP + 40), (140, Y_XC - 20), (138, BASELINE - 50), (140, BASELINE - 4)),
                ((140, BASELINE - 4), (148, BASELINE + 6), (162, BASELINE + 2), (176, BASELINE - 16))], scale=0.96),
        ],
    }
    g["o"] = {"adv": 164, "paths": almond_oval(82, Y_XC_MID, 56, X_CHANCERY / 2.0 + OV_XC - 4, scale=0.94)}
    g["о"] = g["o"]
    g["r"] = {
        "adv": 124,
        "paths": [
            SL([((22, Y_XC + 16), (34, Y_XC + 2), (42, Y_XC + 4), (42, Y_XC + 26)),
                ((42, Y_XC + 26), (42, Y_XC + 96), (42, BASELINE - 48), (42, BASELINE - 4)),
                ((42, BASELINE - 4), (50, BASELINE + 6), (62, BASELINE + 2), (72, BASELINE - 10))], scale=0.94),
            SL([((44, Y_XC + 74), (58, Y_XC + 16), (88, Y_XC - 6), (114, Y_XC + 12))], scale=0.84),
        ],
    }
    g["i"] = {
        "adv": 86,
        "paths": [
            SL([((18, Y_XC + 16), (30, Y_XC + 2), (38, Y_XC + 4), (38, Y_XC + 26)),
                ((38, Y_XC + 26), (38, Y_XC + 96), (38, BASELINE - 48), (40, BASELINE - 4)),
                ((40, BASELINE - 4), (48, BASELINE + 6), (62, BASELINE + 2), (74, BASELINE - 14))], scale=0.94),
            SL([line_to_cubic((36, dot_y - 10), (46, dot_y + 10))], scale=0.88),
        ],
    }
    g["e"] = {
        "adv": 162,
        "paths": [
            SL([((134, Y_XC + 88), (138, Y_XC + 12), (104, Y_XC - 4), (82, Y_XC - 2)),
                ((82, Y_XC - 2), (42, Y_XC + 2), (26, Y_XC + 52), (26, Y_XC_MID + 4)),
                ((26, Y_XC_MID + 4), (26, BASELINE - 10), (54, BASELINE + 6), (94, BASELINE + 4)),
                ((94, BASELINE + 4), (120, BASELINE + 2), (140, BASELINE - 12), (154, BASELINE - 30))], scale=0.92),
            SL([line_to_cubic((30, Y_XC + 96), (134, Y_XC + 80))], scale=0.66),
        ],
    }
    g["д"] = {
        "adv": 172,
        "paths": almond_oval(82, Y_XC_MID, 54, X_CHANCERY / 2.0 + OV_XC - 4, scale=0.90) + [
            SL([((138, Y_XC + 8), (138, Y_XC + 96), (138, BASELINE + 34), (118, Y_DESC_C - 16)),
                ((118, Y_DESC_C - 16), (100, Y_DESC_C + 8), (64, Y_DESC_C + 6), (48, Y_DESC_C - 16))], scale=0.94),
        ],
    }
    g["у"] = {
        "adv": 168,
        "paths": [
            SL([((14, Y_XC + 16), (26, Y_XC + 2), (34, Y_XC + 6), (34, Y_XC + 30)),
                ((34, Y_XC + 30), (34, BASELINE - 12), (56, BASELINE + 6), (86, BASELINE + 2)),
                ((86, BASELINE + 2), (114, BASELINE - 2), (134, Y_XC + 74), (140, Y_XC + 10))], scale=0.90),
            SL([((140, Y_XC + 10), (140, Y_XC + 96), (140, BASELINE + 36), (114, Y_DESC_C - 14)),
                ((114, Y_DESC_C - 14), (92, Y_DESC_C + 8), (58, Y_DESC_C + 6), (42, Y_DESC_C - 14))], scale=0.94),
        ],
    }
    g["р"] = {
        "adv": 172,
        "paths": [
            SL([((22, Y_XC + 16), (34, Y_XC + 2), (42, Y_XC + 4), (42, Y_XC + 26)),
                ((42, Y_XC + 26), (42, Y_XC + 106), (42, BASELINE + 46), (40, Y_DESC_C - 12)),
                ((40, Y_DESC_C - 12), (34, Y_DESC_C + 6), (18, Y_DESC_C + 4), (10, Y_DESC_C - 10))], scale=0.96),
            *almond_oval(100, Y_XC_MID, 54, X_CHANCERY / 2.0 + OV_XC - 4, scale=0.90),
        ],
    }
    g["и"] = {
        "adv": 180,
        "paths": [
            SL([((16, Y_XC + 16), (28, Y_XC + 2), (36, Y_XC + 4), (36, Y_XC + 26)),
                ((36, Y_XC + 26), (36, Y_XC + 94), (36, BASELINE - 46), (38, BASELINE - 6))], scale=0.92),
            SL([((40, BASELINE - 10), (74, Y_XC_MID + 8), (110, Y_XC + 56), (138, Y_XC + 10))], scale=0.76),
            SL([((140, Y_XC + 10), (140, Y_XC + 94), (138, BASELINE - 46), (140, BASELINE - 4)),
                ((140, BASELINE - 4), (148, BASELINE + 6), (162, BASELINE + 2), (174, BASELINE - 14))], scale=0.94),
        ],
    }

    return {
        "id": "chancery",
        "num": "04",
        "group": "refined",
        "title": "Канцеляреска (Chancery Italic)",
        "title_en": "Chancery Italic",
        "subtitle": "Ренессансный курсив · перо 38.2° · наклон 8.3° · φ³·⁵",
        "desc": "Гибрид 01 и 02 в духе Арриги и Германа Цапфа: миндалевидные овалы, компактные строчные H/φ¹·⁵ и высокие «королевские» выносные с флажками.",
        "contrast": f"φ³·⁵ ≈ {PHI**3.5:.2f}:1",
        "angle_label": f"перо {ang:.1f}° · наклон {slant:.1f}°",
        "x_y": Y_XC,
        "desc_y": Y_DESC_C,
        "x_lbl": "1/φ¹·⁵",
        "desc_lbl": "−1/φ²·⁵",
        "glyphs": g,
        "kern": {
            ("K", "a"): -4, ("a", "d"): 6, ("d", "o"): 8, ("o", "o"): 8, ("o", "r"): 6, ("r", "i"): 2, ("i", "e"): 4,
            ("К", "а"): -4, ("а", "д"): 6, ("д", "у"): 16, ("у", "р"): 12, ("р", "и"): 8,
        },
    }


# ---------------------------------------------------------------------------
# 05 · Delicate Connected Spencerian Script
# ---------------------------------------------------------------------------
def build_bilingual_spencerian() -> dict:
    t_thin = 4.6
    t_thick = t_thin * (PHI ** 4.5)
    lt_thin = 4.2
    lt_thick = t_thick * (PHI ** (-0.30))
    slant = SLANT_SPENCER_DEG

    def V(segs: List[Cubic], w_fn: Callable[[float], float]) -> str:
        return variable_stroke(slant_segments(segs, slant), w_fn, cap_start="round", cap_end="round")

    def P(pt: Point) -> Point:
        return slant_point(pt, slant)

    def hl(segs: List[Cubic], scale: float = 1.0) -> str:
        return V(segs, lambda u: lt_thin * scale)

    def sp_oval(cx: float, cy: float, rx: float, ry: float, shade: float = 0.72) -> List[str]:
        l_arc = [
            ((cx + 2, cy - ry), (cx - rx * 0.90, cy - ry), (cx - rx, cy - ry * 0.56), (cx - rx, cy)),
            ((cx - rx, cy), (cx - rx, cy + ry * 0.56), (cx - rx * 0.90, cy + ry), (cx + 2, cy + ry)),
        ]
        r_arc = [
            ((cx + 2, cy - ry), (cx + rx * 0.88, cy - ry), (cx + rx, cy - ry * 0.56), (cx + rx, cy)),
            ((cx + rx, cy), (cx + rx, cy + ry * 0.56), (cx + rx * 0.88, cy + ry), (cx + 2, cy + ry)),
        ]
        return [
            V(l_arc, smooth_swell(lt_thin, lt_thick * shade, peak=0.50, power_in=1.05, power_out=1.05)),
            hl(r_arc, 1.0),
        ]

    g: Dict[str, GlyphSpec] = {}
    dot_y = Y_XC - X_CHANCERY * INV_PHI2 * 0.90
    ry = X_CHANCERY / 2.0 + OV_XC - 2.0

    k_main = [
        hl([((-20, CAP_TOP + 88), (-34, CAP_TOP + 18), (24, CAP_TOP - 28), (78, CAP_TOP - 10)),
            ((78, CAP_TOP - 10), (96, CAP_TOP - 4), (96, CAP_TOP + 4), (94, CAP_TOP + 14))]),
        oval_terminal(*P((-20, CAP_TOP + 88)), t_thin * 1.45, -20.0),
        V([((94, CAP_TOP + 12), (90, CAP_TOP + 130), (88, BASELINE - 110), (76, BASELINE - 14)),
           ((76, BASELINE - 14), (62, BASELINE + 34), (10, BASELINE + 36), (-8, BASELINE + 4)),
           ((-8, BASELINE + 4), (-18, BASELINE - 18), (6, BASELINE - 38), (24, BASELINE - 26))],
          smooth_swell(t_thin, t_thick, peak=0.38, power_in=0.85, power_out=1.35)),
        oval_terminal(*P((24, BASELINE - 26)), t_thin * 1.25, 0.0),
        hl([((268, CAP_TOP + 34), (274, CAP_TOP - 12), (232, CAP_TOP - 16), (206, CAP_TOP + 24)),
            ((206, CAP_TOP + 24), (172, CAP_TOP + 82), (132, Y_XC + 10), (88, Y_XC + 34))]),
        oval_terminal(*P((268, CAP_TOP + 34)), t_thin * 1.35, -18.0),
        V([((112, Y_XC + 14), (138, Y_XC + 42), (174, BASELINE - 56), (206, BASELINE - 4)),
           ((206, BASELINE - 4), (220, BASELINE + 14), (244, BASELINE + 4), (264, BASELINE - 22))],
          smooth_swell(t_thin, t_thick * 0.72, peak=0.36, power_in=0.95, power_out=1.30)),
    ]
    g["K"] = {"adv": 266, "paths": k_main}
    g["К"] = {"adv": 266, "paths": k_main}

    sa_paths = [
        hl([((2, BASELINE - 16), (14, BASELINE - 28), (28, Y_XC + 52), (46, Y_XC + 18))], 0.95),
        *sp_oval(84, Y_XC_MID, 54, ry, shade=0.66),
        V([((140, Y_XC + 6), (140, Y_XC + 82), (138, BASELINE - 46), (140, BASELINE - 4)),
           ((140, BASELINE - 4), (148, BASELINE + 10), (168, BASELINE + 2), (188, BASELINE - 34))],
          smooth_swell(lt_thin, lt_thick * 0.86, peak=0.36, power_in=0.80, power_out=1.25)),
    ]
    g["a"] = {"adv": 176, "paths": sa_paths}
    g["а"] = {"adv": 176, "paths": sa_paths}
    g["d"] = {
        "adv": 180,
        "paths": sp_oval(84, Y_XC_MID, 54, ry, shade=0.66) + [
            hl([((138, Y_XC + 12), (150, CAP_TOP + 98), (178, CAP_TOP + 22), (162, CAP_TOP + 2)),
                ((162, CAP_TOP + 2), (148, CAP_TOP - 10), (138, CAP_TOP + 18), (140, CAP_TOP + 62))]),
            V([((140, CAP_TOP + 62), (140, Y_XC + 10), (138, BASELINE - 48), (140, BASELINE - 4)),
               ((140, BASELINE - 4), (148, BASELINE + 10), (168, BASELINE + 2), (190, BASELINE - 34))],
              smooth_swell(lt_thin, lt_thick * 0.90, peak=0.42, power_in=0.78, power_out=1.25)),
        ],
    }
    g["o"] = {
        "adv": 168,
        "paths": sp_oval(84, Y_XC_MID, 56, ry, shade=0.74) + [
            hl([((128, Y_XC + 12), (118, Y_XC + 30), (132, Y_XC + 40), (154, Y_XC + 30)),
                ((154, Y_XC + 30), (166, Y_XC + 24), (176, Y_XC + 16), (186, Y_XC + 12))]),
        ],
    }
    g["о"] = g["o"]
    g["r"] = {
        "adv": 124,
        "paths": [
            hl([((10, Y_XC + 42), (24, Y_XC + 14), (38, Y_XC - 8), (44, Y_XC + 8))]),
            V([((44, Y_XC + 8), (44, Y_XC + 84), (42, BASELINE - 46), (46, BASELINE - 4)),
               ((46, BASELINE - 4), (56, BASELINE + 10), (78, BASELINE + 2), (102, BASELINE - 36))],
              smooth_swell(lt_thin, lt_thick * 0.84, peak=0.38, power_in=0.80, power_out=1.25)),
            hl([((44, Y_XC + 64), (58, Y_XC + 12), (82, Y_XC - 8), (104, Y_XC + 10))]),
            oval_terminal(*P((104, Y_XC + 12)), lt_thin * 1.45, -12.0),
        ],
    }
    g["i"] = {
        "adv": 94,
        "paths": [
            hl([((6, BASELINE - 34), (22, Y_XC + 88), (34, Y_XC + 34), (44, Y_XC + 6))]),
            V([((44, Y_XC + 6), (44, Y_XC + 84), (42, BASELINE - 46), (46, BASELINE - 4)),
               ((46, BASELINE - 4), (56, BASELINE + 10), (78, BASELINE + 2), (100, BASELINE - 34))],
              smooth_swell(lt_thin, lt_thick * 0.86, peak=0.36, power_in=0.78, power_out=1.25)),
            oval_terminal(*P((48, dot_y)), lt_thin * 1.95, -20.0),
        ],
    }
    g["e"] = {
        "adv": 182,
        "paths": [
            V([((14, BASELINE - 30), (62, Y_XC + 124), (128, Y_XC + 42), (124, Y_XC + 8)),
               ((124, Y_XC + 8), (118, Y_XC - 10), (80, Y_XC - 8), (54, Y_XC + 28)),
               ((54, Y_XC + 28), (30, Y_XC + 64), (34, BASELINE - 8), (82, BASELINE + 4)),
               ((82, BASELINE + 4), (126, BASELINE + 12), (168, BASELINE - 14), (212, BASELINE - 60))],
              lambda u: (
                  lt_thin if u < 0.34 else
                  lt_thin + (lt_thick * 0.72 - lt_thin) * (math.sin(min(1.0, (u - 0.34) / 0.36) * math.pi) ** 1.05)
                  if u < 0.70 else lt_thin * (1.0 - 0.15 * (u - 0.70) / 0.30)
              )),
        ],
    }
    g["д"] = {
        "adv": 184,
        "paths": sp_oval(84, Y_XC_MID, 54, ry, shade=0.66) + [
            V([((140, Y_XC + 6), (140, Y_XC + 104), (140, BASELINE + 44), (122, Y_DESC_C - 10)),
               ((122, Y_DESC_C - 10), (104, Y_DESC_C + 14), (66, Y_DESC_C + 10), (58, Y_DESC_C - 24)),
               ((58, Y_DESC_C - 24), (50, Y_DESC_C - 66), (122, BASELINE + 8), (192, BASELINE - 36))],
              smooth_swell(lt_thin, lt_thick * 0.84, peak=0.30, power_in=0.80, power_out=1.30)),
        ],
    }
    g["у"] = {
        "adv": 184,
        "paths": [
            V([((26, Y_XC + 6), (26, Y_XC + 96), (34, BASELINE - 2), (76, BASELINE + 4)),
               ((76, BASELINE + 4), (108, BASELINE + 6), (132, Y_XC + 74), (140, Y_XC + 6))],
              smooth_swell(lt_thin, lt_thick * 0.74, peak=0.30, power_in=0.78, power_out=1.25)),
            V([((140, Y_XC + 6), (140, Y_XC + 104), (140, BASELINE + 44), (120, Y_DESC_C - 10)),
               ((120, Y_DESC_C - 10), (102, Y_DESC_C + 14), (64, Y_DESC_C + 10), (56, Y_DESC_C - 24)),
               ((56, Y_DESC_C - 24), (48, Y_DESC_C - 66), (122, BASELINE + 8), (192, BASELINE - 34))],
              smooth_swell(lt_thin, lt_thick * 0.84, peak=0.30, power_in=0.80, power_out=1.30)),
        ],
    }
    g["р"] = {
        "adv": 186,
        "paths": [
            V([((44, Y_XC + 6), (44, Y_XC + 110), (44, BASELINE + 48), (44, Y_DESC_C - 6))],
              smooth_swell(lt_thin, lt_thick * 0.88, peak=0.40, power_in=0.78, power_out=1.18)),
            hl([((44, Y_DESC_C - 6), (34, Y_DESC_C + 10), (16, Y_DESC_C + 4), (12, Y_DESC_C - 14))]),
            *sp_oval(104, Y_XC_MID, 54, ry, shade=0.68),
            hl([((148, BASELINE - 26), (160, BASELINE - 4), (176, BASELINE - 12), (192, BASELINE - 36))]),
        ],
    }
    g["и"] = {
        "adv": 208,
        "paths": [
            V([((40, Y_XC + 6), (40, Y_XC + 88), (38, BASELINE - 46), (42, BASELINE - 4))],
              smooth_swell(lt_thin, lt_thick * 0.82, peak=0.42, power_in=0.80, power_out=1.12)),
            hl([((42, BASELINE - 4), (78, Y_XC_MID + 14), (114, Y_XC + 64), (144, Y_XC + 6))]),
            V([((144, Y_XC + 6), (144, Y_XC + 88), (142, BASELINE - 46), (146, BASELINE - 4)),
               ((146, BASELINE - 4), (158, BASELINE + 12), (192, BASELINE + 2), (228, BASELINE - 50))],
              smooth_swell(lt_thin, lt_thick * 0.84, peak=0.34, power_in=0.80, power_out=1.28)),
        ],
    }

    return {
        "id": "spencerian",
        "num": "05",
        "group": "refined",
        "title": "Воздушный Спенсериан",
        "title_en": "Delicate Spencerian Script",
        "subtitle": "Слитное письмо XIX в. · наклон 20.9° · φ⁴·⁵",
        "desc": "Самый тонкий и поэтичный вариант: волосяные штрихи 4.2 px, контраст 8.71:1, глубокий наклон atan(1/φ²), петля на d, слитные связки и финальные росчерки.",
        "contrast": f"φ⁴·⁵ ≈ {PHI**4.5:.2f}:1",
        "angle_label": f"наклон {slant:.1f}°",
        "x_y": Y_XC,
        "desc_y": Y_DESC_C,
        "x_lbl": "1/φ¹·⁵",
        "desc_lbl": "−1/φ²·⁵",
        "glyphs": g,
        "kern": {
            ("K", "a"): -6, ("a", "d"): -6, ("d", "o"): -6, ("o", "o"): 2, ("o", "r"): 4, ("r", "i"): -4, ("i", "e"): -8,
            ("К", "а"): -4, ("а", "д"): -6, ("д", "у"): 18, ("у", "р"): 16, ("р", "и"): 0,
        },
    }


# ---------------------------------------------------------------------------
# 06 · Jewel Swash Display Serif
# ---------------------------------------------------------------------------
def build_bilingual_swash_display() -> dict:
    t_thin = 6.8
    t_thick = t_thin * (PHI ** 4)
    lt_thin = 6.2
    lt_thick = t_thick * LOWER_SCALE

    def V(segs: List[Cubic], w_fn: Callable[[float], float]) -> str:
        return variable_stroke(segs, w_fn, cap_start="round", cap_end="round")

    def jewel_oval(cx: float, cy: float, rx: float, ry: float, shade: float = 0.94) -> List[str]:
        l_arc = [
            ((cx, cy - ry), (cx - rx * 0.92, cy - ry), (cx - rx, cy - ry * 0.58), (cx - rx, cy)),
            ((cx - rx, cy), (cx - rx, cy + ry * 0.58), (cx - rx * 0.92, cy + ry), (cx, cy + ry)),
        ]
        r_arc = [
            ((cx, cy - ry), (cx + rx * 0.92, cy - ry), (cx + rx, cy - ry * 0.58), (cx + rx, cy)),
            ((cx + rx, cy), (cx + rx, cy + ry * 0.58), (cx + rx * 0.92, cy + ry), (cx, cy + ry)),
        ]
        return [
            V(l_arc, smooth_swell(lt_thin * 0.95, lt_thick * shade, peak=0.50, power_in=1.15, power_out=1.15)),
            V(r_arc, smooth_swell(lt_thin * 0.95, lt_thick * shade, peak=0.50, power_in=1.15, power_out=1.15)),
        ]

    g: Dict[str, GlyphSpec] = {}
    ry = X_DISP / 2.0 + OV_XD - 3.0
    dot_y = Y_XD - X_DISP * INV_PHI2 * 0.85

    k_base = [
        flared_stem(56, CAP_TOP + 2, BASELINE - 2, t_thick, flare=0.14),
        razor_serif(56, CAP_TOP + 3, 38, t_thin),
        razor_serif(56, BASELINE - 3, 40, t_thin),
        V([((244, CAP_TOP + 20), (222, CAP_TOP - 4), (192, CAP_TOP + 12), (160, CAP_TOP + 70)),
           ((160, CAP_TOP + 70), (126, CAP_TOP + 132), (92, Y_XD + 32), (62, Y_XD + 56))],
          smooth_swell(t_thin * 0.9, t_thin * 1.65, peak=0.45, power_in=1.1, power_out=1.1)),
        oval_terminal(246, CAP_TOP + 22, t_thin * 1.95, -10.0),
    ]
    g["K"] = {
        "adv": 274,
        "paths": k_base + [
            V([((114, Y_XD + 16), (156, Y_XD + 78), (196, BASELINE - 24), (236, BASELINE + 20)),
               ((236, BASELINE + 20), (274, BASELINE + 54), (324, BASELINE + 56), (362, BASELINE + 34))],
              smooth_swell(t_thin, t_thick * 0.94, peak=0.34, power_in=0.90, power_out=1.45)),
        ],
    }
    g["К"] = {
        "adv": 272,
        "paths": k_base + [
            V([((118, Y_XD + 12), (166, Y_XD + 76), (196, BASELINE - 18), (236, BASELINE + 20)),
               ((236, BASELINE + 20), (274, BASELINE + 54), (322, BASELINE + 56), (358, BASELINE + 34))],
              smooth_swell(t_thin, t_thick * 0.94, peak=0.34, power_in=0.90, power_out=1.45)),
        ],
    }
    g["a"] = {
        "adv": 200,
        "paths": [
            V([((38, Y_XD + 46), (50, Y_XD - 2), (112, Y_XD - 6), (142, Y_XD + 28)),
               ((142, Y_XD + 28), (156, Y_XD + 46), (156, BASELINE - 44), (158, BASELINE - 6))],
              lambda u: (
                  lt_thin * 0.95 if u < 0.34 else
                  lt_thin * 0.95 + (lt_thick * 0.94 - lt_thin * 0.95) * math.sin(min(1.0, (u - 0.34) / 0.22) * math.pi / 2.0)
                  if u < 0.88 else lt_thick * 0.94 * (1.0 - 0.35 * (u - 0.88) / 0.12)
              )),
            oval_terminal(42, Y_XD + 46, lt_thin * 2.25, 0.0),
            V([((158, BASELINE - 14), (164, BASELINE + 4), (178, BASELINE + 2), (188, BASELINE - 10))], lambda u: lt_thin * 0.95),
            V([((154, Y_XD + 114), (104, Y_XD + 106), (26, Y_XD + 128), (26, BASELINE - 62)),
               ((26, BASELINE - 62), (26, BASELINE + 2), (88, BASELINE + 12), (156, BASELINE - 38))],
              smooth_swell(lt_thin * 0.95, lt_thick * 0.84, peak=0.48, power_in=1.1, power_out=1.15)),
        ],
    }
    g["а"] = {
        "adv": 206,
        "paths": [
            flared_stem(158, Y_XD + 6, BASELINE - 4, lt_thick * 0.94, flare=0.12),
            razor_serif(158, Y_XD + 6, 22, lt_thin),
            V([((158, BASELINE - 14), (164, BASELINE + 4), (178, BASELINE + 2), (190, BASELINE - 10))], lambda u: lt_thin * 0.95),
            V([((154, Y_XD + 38), (118, Y_XD - 8), (28, Y_XD + 10), (28, Y_XD_MID)),
               ((28, Y_XD_MID), (28, BASELINE + 6), (104, BASELINE + 16), (154, BASELINE - 38))],
              smooth_swell(lt_thin * 0.95, lt_thick * 0.88, peak=0.50, power_in=1.12, power_out=1.12)),
        ],
    }
    g["d"] = {
        "adv": 222,
        "paths": [
            flared_stem(174, CAP_TOP + 2, BASELINE - 4, lt_thick * 0.96, flare=0.14),
            razor_serif(168, CAP_TOP + 3, 28, lt_thin),
            V([((174, BASELINE - 14), (182, BASELINE + 4), (196, BASELINE + 2), (208, BASELINE - 10))], lambda u: lt_thin * 0.95),
            V([((170, Y_XD + 38), (126, Y_XD - 8), (30, Y_XD + 10), (30, Y_XD_MID)),
               ((30, Y_XD_MID), (30, BASELINE + 6), (114, BASELINE + 16), (170, BASELINE - 38))],
              smooth_swell(lt_thin * 0.95, lt_thick * 0.90, peak=0.50, power_in=1.12, power_out=1.12)),
        ],
    }
    g["o"] = {"adv": 216, "paths": jewel_oval(108, Y_XD_MID, 80, ry, shade=0.94)}
    g["о"] = g["o"]
    g["r"] = {
        "adv": 152,
        "paths": [
            flared_stem(46, Y_XD + 6, BASELINE - 4, lt_thick * 0.96, flare=0.12),
            razor_serif(38, Y_XD + 6, 22, lt_thin),
            razor_serif(46, BASELINE - 3, 30, lt_thin),
            V([((48, Y_XD + 78), (64, Y_XD + 12), (98, Y_XD - 8), (128, Y_XD + 18))],
              smooth_swell(lt_thin * 0.9, lt_thin * 1.5, peak=0.50, power_in=1.1, power_out=1.1)),
            oval_terminal(128, Y_XD + 24, lt_thin * 2.45, 0.0),
        ],
    }
    g["i"] = {
        "adv": 98,
        "paths": [
            flared_stem(48, Y_XD + 6, BASELINE - 4, lt_thick * 0.96, flare=0.12),
            razor_serif(40, Y_XD + 6, 22, lt_thin),
            razor_serif(48, BASELINE - 3, 28, lt_thin),
            oval_terminal(48, dot_y, lt_thin * 2.75, 0.0),
        ],
    }
    g["e"] = {
        "adv": 200,
        "paths": [
            V([((176, Y_XD + 104), (176, Y_XD + 16), (132, Y_XD - 4), (102, Y_XD - 4)),
               ((102, Y_XD - 4), (54, Y_XD - 2), (26, Y_XD + 52), (26, Y_XD_MID + 2)),
               ((26, Y_XD_MID + 2), (26, BASELINE - 4), (66, BASELINE + 6), (112, BASELINE + 4)),
               ((112, BASELINE + 4), (144, BASELINE + 2), (166, BASELINE - 14), (180, BASELINE - 38))],
              lambda u: (
                  lt_thin + (lt_thick * 0.72 - lt_thin) * math.sin(u / 0.24 * math.pi)
                  if u < 0.24 else
                  lt_thin + (lt_thick * 0.92 - lt_thin) * (math.sin(min(1.0, (u - 0.24) / 0.56) * math.pi) ** 1.1)
                  if u < 0.80 else lt_thin * 0.98
              )),
            V([line_to_cubic((30, Y_XD + 106), (174, Y_XD + 102))], lambda u: lt_thin * 0.96),
        ],
    }
    g["д"] = {
        "adv": 244,
        "paths": [
            V([line_to_cubic((54, Y_XD + 4), (184, Y_XD + 4))], lambda u: lt_thin * 1.1),
            V([((72, Y_XD + 6), (68, Y_XD + 104), (56, BASELINE - 56), (40, BASELINE - 4))],
              smooth_swell(lt_thin * 1.15, lt_thick * 0.56, peak=0.45, power_in=0.95, power_out=0.95)),
            flared_stem(174, Y_XD + 4, BASELINE - 4, lt_thick * 0.94, flare=0.10),
            V([line_to_cubic((20, BASELINE - 4), (218, BASELINE - 4))], lambda u: lt_thin * 1.15),
            V([((26, BASELINE - 4), (24, BASELINE + 26), (18, BASELINE + 48), (10, BASELINE + 58))],
              smooth_swell(lt_thin * 0.9, lt_thick * 0.54, peak=0.34, power_in=0.85, power_out=1.35)),
            V([((212, BASELINE - 4), (212, BASELINE + 26), (208, BASELINE + 48), (202, BASELINE + 58))],
              smooth_swell(lt_thin * 0.9, lt_thick * 0.56, peak=0.34, power_in=0.85, power_out=1.35)),
        ],
    }
    g["у"] = {
        "adv": 208,
        "paths": [
            V([((32, Y_XD + 8), (58, Y_XD + 82), (86, BASELINE - 74), (104, BASELINE - 10))],
              smooth_swell(lt_thin, lt_thick * 0.90, peak=0.45, power_in=0.72, power_out=1.05)),
            razor_serif(34, Y_XD + 5, 18, lt_thin),
            V([((174, Y_XD + 8), (144, Y_XD + 94), (102, BASELINE + 24), (62, Y_DESC_D_LOW - 10)),
               ((62, Y_DESC_D_LOW - 10), (46, Y_DESC_D_LOW + 6), (26, Y_DESC_D_LOW + 4), (22, Y_DESC_D_LOW - 12))],
              smooth_swell(lt_thin * 0.95, lt_thin * 1.75, peak=0.42, power_in=1.1, power_out=1.1)),
            razor_serif(174, Y_XD + 5, 22, lt_thin),
            oval_terminal(28, Y_DESC_D_LOW - 14, lt_thin * 2.55, 0.0),
        ],
    }
    g["р"] = {
        "adv": 222,
        "paths": [
            flared_stem(48, Y_XD + 6, Y_DESC_D_LOW - 4, lt_thick * 0.96, flare=0.14),
            razor_serif(40, Y_XD + 6, 22, lt_thin),
            razor_serif(48, Y_DESC_D_LOW - 3, 30, lt_thin),
            V([((52, Y_XD + 38), (96, Y_XD - 8), (192, Y_XD + 10), (192, Y_XD_MID)),
               ((192, Y_XD_MID), (192, BASELINE + 6), (108, BASELINE + 16), (52, BASELINE - 38))],
              smooth_swell(lt_thin * 0.95, lt_thick * 0.90, peak=0.50, power_in=1.12, power_out=1.12)),
        ],
    }
    g["и"] = {
        "adv": 234,
        "paths": [
            flared_stem(48, Y_XD + 6, BASELINE - 4, lt_thick * 0.94, flare=0.12),
            razor_serif(48, Y_XD + 5, 26, lt_thin),
            razor_serif(48, BASELINE - 3, 26, lt_thin),
            V([line_to_cubic((50, BASELINE - 12), (182, Y_XD + 12))], lambda u: lt_thin * 1.05),
            flared_stem(184, Y_XD + 6, BASELINE - 4, lt_thick * 0.96, flare=0.12),
            razor_serif(184, Y_XD + 5, 26, lt_thin),
            razor_serif(184, BASELINE - 3, 26, lt_thin),
        ],
    }

    return {
        "id": "swash-display",
        "num": "06",
        "group": "refined",
        "title": "Ювелирная каллиграфическая антиква",
        "title_en": "Jewel Swash Display Serif",
        "subtitle": "Прямой акцидентный · контраст φ⁴ (6.85:1) · капли и росчерк K/К",
        "desc": "Дух Cartier / Мариинского театра / Poetica: прямой благородный силуэт, тончайшие засечки, каплевидные окончания и длинная росчерковая нога у K и К.",
        "contrast": f"φ⁴ ≈ {PHI**4:.2f}:1",
        "angle_label": "прямой 0°",
        "x_y": Y_XD,
        "desc_y": Y_DESC_D_LOW,
        "x_lbl": "1/φ¹·²⁵",
        "desc_lbl": "−1/φ²·⁷⁵",
        "glyphs": g,
        "kern": {
            ("K", "a"): -12, ("a", "d"): 8, ("d", "o"): 8, ("o", "o"): 10, ("o", "r"): 8, ("r", "i"): 6, ("i", "e"): 8,
            ("К", "а"): -10, ("а", "д"): 14, ("д", "у"): 4, ("у", "р"): 10, ("р", "и"): 12,
        },
    }


def build_all_bilingual() -> List[dict]:
    return [
        build_bilingual_broad_nib(),
        build_bilingual_pointed_pen(),
        build_bilingual_brush(),
        build_bilingual_chancery(),
        build_bilingual_spencerian(),
        build_bilingual_swash_display(),
    ]
