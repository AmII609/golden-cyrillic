"""
Phi Chancery (Regular) — Complete Bilingual Cyrillic + Latin Master Typeface.

1000 UPM native y-up glyph architecture implementing:
  - Golden Ratio metrics: CAP=700, x-height=CAP/φ^1.5 (340), descender=-CAP/φ^2.5 (-210)
  - Kepler broad-nib angle: atan(1/√φ) = 38.17°, golden slant: atan(1/φ⁴) = 8.30°
  - Noordzij hybrid Translation + subtle Expansion (`quill_scale`)
  - Sofie Beier optimal legibility contrast: φ^3.2 ≈ 4.66:1
  - Optical illusions compensated:
      * Round overshoot 1/φ⁸ (2.13%) + pointed apex overshoot
      * Horizontal-Vertical illusion thinning (HV_COMP = 0.88)
      * Acute-junction dark-spot thinning (`taper_in` / `taper_out`)
  - Frank Blokland unitized sidebearing rhythm + bilingual kerning table

Coverage (~150 glyphs):
  - Full Latin Uppercase (A–Z) & Lowercase (a–z)
  - Full Russian Cyrillic Uppercase (А–Я, Ё) & Lowercase (а–я, ё)
  - Numerals (0–9) & Editorial Punctuation (.,:;!?-–—'"«»()[]/&№φ·+=)
"""

from __future__ import annotations

import math
from typing import Callable, Dict, List, Tuple

import numpy as np

from .math_phi import (
    ANGLE_CHANCERY_DEG,
    INV_PHI,
    INV_PHI2,
    INV_PHI4,
    LOWER_SCALE,
    PHI,
    SLANT_CHANCERY_DEG,
    Cubic,
    Point,
    line_to_cubic,
)
from .strokes import (
    HV_COMP,
    broad_nib_contours_yup,
    broad_nib_oval_yup,
    diamond_dot_yup,
    quill_scale,
)

# ---------------------------------------------------------------------------
# Master 1000 UPM Golden Metrics (y-up, baseline = 0)
# ---------------------------------------------------------------------------
UPM: int = 1000
CAP: float = 700.0
ASC: float = 720.0
X_H: float = CAP / (PHI ** 1.5)              # 340.1
DESC: float = -CAP / (PHI ** 2.5)            # -210.2 (X_H / |DESC| = φ exact!)
DESC_CAP: float = -CAP * INV_PHI4            # -102.1 (Д, Ц, Щ hanging legs)
DESC_LOW_LEG: float = -66.0                  # lowercase ц, щ hanging leg
Y_LOWER: float = CAP * INV_PHI2              # 267.4 (shared golden crossbar axis)
Y_UPPER: float = CAP * INV_PHI               # 432.6
Y_MID: float = CAP * 0.50                    # 350.0
Y_XMID: float = X_H * 0.50                   # 170.0

OV_CAP: float = CAP / (PHI ** 8)             # 14.9 (2.13% round overshoot)
OV_X: float = X_H / (PHI ** 8)               # 7.2  (2.13% round overshoot)
OV_APEX: float = 11.0                        # pointed vertex overshoot

NIB_ANG: float = ANGLE_CHANCERY_DEG          # 38.17° (Kepler angle)
SLANT: float = SLANT_CHANCERY_DEG            # 8.30°  (atan(1/φ⁴))

# Beier-calibrated optimal calligraphic contrast: φ^3.1 ≈ 4.44:1 (rich legibility at 18–88px!)
NIB_W: float = 70.0
NIB_H: float = NIB_W / (PHI ** 3.1)          # 15.77
LW: float = NIB_W * LOWER_SCALE              # 62.1
LH: float = LW / (PHI ** 3.1)                # 13.98

# Blokland unitized rhythm base (n-counter = X_H / φ ≈ 210)
W_N: float = 196.0                           # stem-to-stem width of n/н
LSB_STEM: float = 68.0
LSB_ROUND: float = 52.0
DOT_Y: float = X_H + X_H * INV_PHI2 * 0.80   # ~444

GlyphContours = Tuple[int, List[List[np.ndarray]]]  # (advance_width, list_of_stroke_ring_lists)


# ---------------------------------------------------------------------------
# Reusable Chancery Calligraphic Primitives
# ---------------------------------------------------------------------------
def SU(
    segs: List[Cubic],
    scale: float = 1.0,
    bloom: float = 0.06,
    taper_in: float = 0.0,
    taper_out: float = 0.0,
    n_per_seg: int = 40,
) -> List[np.ndarray]:
    """Uppercase Kepler broad-nib stroke with Noordzij subtle expansion & junction taper."""
    return broad_nib_contours_yup(
        segs, NIB_W, NIB_H, angle_deg=NIB_ANG, slant_deg=SLANT,
        scale_fn=quill_scale(base=scale, bloom=bloom, taper_in=taper_in, taper_out=taper_out),
        n_per_seg=n_per_seg,
    )


def SL(
    segs: List[Cubic],
    scale: float = 1.0,
    bloom: float = 0.05,
    taper_in: float = 0.0,
    taper_out: float = 0.0,
    n_per_seg: int = 38,
) -> List[np.ndarray]:
    """Lowercase Kepler broad-nib stroke with optical compensations."""
    return broad_nib_contours_yup(
        segs, LW, LH, angle_deg=NIB_ANG, slant_deg=SLANT,
        scale_fn=quill_scale(base=scale, bloom=bloom, taper_in=taper_in, taper_out=taper_out),
        n_per_seg=n_per_seg,
    )


def SH_CAP(x0: float, x1: float, y: float, scale: float = 0.78) -> List[np.ndarray]:
    """Horizontal uppercase bar with Horizontal-Vertical illusion thinning (HV_COMP)."""
    return SU([line_to_cubic((x0, y), (x1, y))], scale=scale * HV_COMP, bloom=0.0, n_per_seg=16)


def SH_LOW(x0: float, x1: float, y: float, scale: float = 0.76) -> List[np.ndarray]:
    """Horizontal lowercase bar with Horizontal-Vertical illusion thinning (HV_COMP)."""
    return SL([line_to_cubic((x0, y), (x1, y))], scale=scale * HV_COMP, bloom=0.0, n_per_seg=14)


def cap_stem(x: float, y0: float = 8.0, y1: float = CAP - 10.0, flag: bool = True, foot: bool = True) -> List[List[np.ndarray]]:
    out = []
    if flag:
        out.append(SU([
            ((x - 56, y1 - 26), (x - 28, y1 + 16), (x - 4, y1 + 8), (x, y1 - 28)),
            ((x, y1 - 28), (x, (y0 + y1) * 0.55), (x, y0 + 160), (x, y0)),
        ], scale=0.98))
    else:
        out.append(SU([line_to_cubic((x, y1), (x, y0))], scale=0.98))
    if foot:
        out.append(SU([((x - 38, y0 - 4), (x - 12, y0 + 2), (x + 16, y0 + 2), (x + 42, y0 + 8))], scale=0.52, bloom=0.0, n_per_seg=14))
    return out


def low_stem(x: float, y0: float = 6.0, y1: float = X_H - 6.0, entry: bool = True, exit_tick: bool = True) -> List[List[np.ndarray]]:
    segs: List[Cubic] = []
    if entry:
        segs.append(((x - 32, y1 - 24), (x - 14, y1 + 4), (x - 2, y1 + 2), (x, y1 - 30)))
        segs.append(((x, y1 - 30), (x, y1 * 0.55), (x, y0 + 70), (x, y0)))
    else:
        segs.append(((x, y1), (x, y1 * 0.58), (x, y0 + 70), (x, y0)))
    if exit_tick:
        segs.append(((x, y0), (x + 12, y0 - 12), (x + 34, y0 - 6), (x + 56, y0 + 22)))
    return [SL(segs, scale=0.94)]


def asc_stem(x: float, y0: float = 6.0, y1: float = CAP - 8.0, exit_tick: bool = True, flag_right: bool = True) -> List[List[np.ndarray]]:
    segs: List[Cubic] = []
    if flag_right:
        segs.append(((x + 54, y1 - 12), (x + 26, y1 + 14), (x, y1 - 6), (x, y1 - 54)))
    else:
        segs.append(((x - 42, y1 - 16), (x - 18, y1 + 10), (x, y1 - 4), (x, y1 - 48)))
    segs.append(((x, y1 - 50), (x, X_H + 40), (x, y0 + 72), (x, y0)))
    if exit_tick:
        segs.append(((x, y0), (x + 12, y0 - 12), (x + 34, y0 - 6), (x + 54, y0 + 20)))
    return [SL(segs, scale=0.96)]


def almond_low(cx: float, cy: float, rx: float, ry: float, scale: float = 0.91) -> List[List[np.ndarray]]:
    """Pointed Renaissance Chancery almond counter (Arrighi / Zapf DNA)."""
    left_half = SL([
        ((cx + rx * 0.24, cy + ry), (cx - rx * 0.44, cy + ry * 0.96), (cx - rx, cy + ry * 0.34), (cx - rx, cy - ry * 0.08)),
        ((cx - rx, cy - ry * 0.08), (cx - rx, cy - ry * 0.72), (cx - rx * 0.44, cy - ry * 1.04), (cx - rx * 0.08, cy - ry)),
    ], scale=scale, bloom=0.04)
    right_half = SL([
        ((cx - rx * 0.08, cy - ry), (cx + rx * 0.46, cy - ry * 0.94), (cx + rx, cy - ry * 0.32), (cx + rx, cy + ry * 0.08)),
        ((cx + rx, cy + ry * 0.08), (cx + rx, cy + ry * 0.74), (cx + rx * 0.54, cy + ry * 1.02), (cx + rx * 0.24, cy + ry)),
    ], scale=scale, bloom=0.04)
    return [left_half, right_half]


def arch_branch(x0: float, x1: float, y_top: float = X_H, y_bot: float = 6.0, exit_tick: bool = True) -> List[np.ndarray]:
    """Chancery branching arch springing from stem at golden height X_H / φ."""
    w = x1 - x0
    segs: List[Cubic] = [
        ((x0 + 4, y_top * INV_PHI), (x0 + w * 0.28, y_top + 10), (x1 - w * 0.14, y_top + 12), (x1, y_top - 66)),
        ((x1, y_top - 66), (x1, y_top * 0.44), (x1, y_bot + 64), (x1, y_bot)),
    ]
    if exit_tick:
        segs.append(((x1, y_bot), (x1 + 12, y_bot - 12), (x1 + 32, y_bot - 6), (x1 + 52, y_bot + 20)))
    return SL(segs, scale=0.92, taper_in=0.22)


def dot_low(cx: float, cy: float = DOT_Y, scale: float = 1.05) -> List[np.ndarray]:
    return diamond_dot_yup(cx, cy, LW * 1.15, LH * 1.35, NIB_ANG, SLANT, scale=scale)


def dot_cap(cx: float, cy: float, scale: float = 1.02) -> List[np.ndarray]:
    return diamond_dot_yup(cx, cy, NIB_W * 1.12, NIB_H * 1.30, NIB_ANG, SLANT, scale=scale)


def dot_punct(cx: float, cy: float, scale: float = 1.25) -> List[np.ndarray]:
    """Richer diamond punctuation lozenge so periods/colons read crisply at 18–24px."""
    return diamond_dot_yup(cx, cy, LW * 1.35, LH * 1.85, NIB_ANG, SLANT, scale=scale)


def breve_mark(cx: float, cy: float, is_cap: bool = False) -> List[np.ndarray]:
    fn = SU if is_cap else SL
    w = 78.0 if is_cap else 64.0
    h = 42.0 if is_cap else 36.0
    return fn([((cx - w, cy + h), (cx - w * 0.45, cy - 8), (cx + w * 0.45, cy - 8), (cx + w, cy + h))], scale=0.82, bloom=0.0)


def serif_bar(x0: float, x1: float, y: float, scale: float = 0.54) -> List[np.ndarray]:
    return SU([line_to_cubic((x0, y), (x1, y))], scale=scale, bloom=0.0, n_per_seg=12)


# ---------------------------------------------------------------------------
# Master Bilingual Glyph Dictionary (~150 Glyphs)
# ---------------------------------------------------------------------------
def build_phi_chancery_glyphs() -> Dict[str, GlyphContours]:
    G: Dict[str, GlyphContours] = {}
    ry_low = X_H / 2.0 + OV_X - 6.0

    # =========================================================================
    # 1. LATIN UPPERCASE (A–Z)
    # =========================================================================
    # A (crossbar strictly on Y_LOWER = CAP / φ², apex with OV_APEX & junction taper!)
    cx = 286.0
    G["A"] = (572, [
        SU([((cx - 4, CAP + OV_APEX), (cx - 76, CAP * 0.62), (cx - 148, CAP * 0.25), (62, 6))], scale=0.92, taper_in=0.14),
        SU([((cx + 4, CAP + OV_APEX), (cx + 76, CAP * 0.62), (cx + 148, CAP * 0.25), (506, 6))], scale=0.98, taper_in=0.14),
        SU([((cx - 46, CAP - 18), (cx - 22, CAP + 10), (cx - 4, CAP + 12), (cx + 12, CAP + 4))], scale=0.52, bloom=0.0),
        SH_CAP(144, 424, Y_LOWER, scale=0.78),
        serif_bar(24, 108, 4),
        serif_bar(456, 552, 4),
    ])

    # B (upper bowl / lower bowl split at Y_UPPER - 32 ~ golden optical waist!)
    G["B"] = (536, cap_stem(106) + [
        SU([
            ((104, CAP - 12), (240, CAP + 6), (402, CAP - 20), (402, 536)),
            ((402, 536), (402, 424), (274, 376), (112, 376)),
        ], scale=0.90, taper_in=0.12),
        SU([
            ((112, 376), (294, 384), (446, 336), (446, 186)),
            ((446, 186), (446, 34), (288, -6), (104, 8)),
        ], scale=0.94, taper_in=0.14),
    ])

    # C (generous Kepler oval opening with Chancery finial)
    G["C"] = (518, [
        SU([
            ((456, CAP - 78), (432, CAP + 8), (350, CAP + OV_CAP), (282, CAP + OV_CAP)),
            ((282, CAP + OV_CAP), (156, CAP + OV_CAP - 8), (74, CAP * 0.68), (74, Y_MID)),
            ((74, Y_MID), (74, CAP * 0.24), (160, -OV_CAP), (290, -OV_CAP)),
            ((290, -OV_CAP), (366, -OV_CAP + 4), (424, 24), (464, 72)),
        ], scale=0.96),
    ])

    # D
    G["D"] = (564, cap_stem(106) + [
        SU([
            ((104, CAP - 10), (266, CAP + 10), (478, CAP - 64), (478, Y_MID + 6)),
            ((478, Y_MID + 6), (478, 72), (290, -8), (104, 8)),
        ], scale=0.96, taper_in=0.10),
    ])

    # E (horizontal bars thinned by HV_COMP, middle bar on Y_UPPER - 58)
    G["E"] = (486, cap_stem(106) + [
        SU([((104, CAP - 12), (240, CAP - 8), (344, CAP - 8), (420, CAP + 8))], scale=0.80 * HV_COMP),
        SH_CAP(106, 368, 374, scale=0.76),
        SU([((104, 8), (246, 2), (356, 4), (434, 24))], scale=0.84 * HV_COMP),
    ])

    # F
    G["F"] = (456, cap_stem(106) + [
        SU([((104, CAP - 12), (236, CAP - 8), (336, CAP - 8), (412, CAP + 8))], scale=0.80 * HV_COMP),
        SH_CAP(106, 356, 374, scale=0.76),
    ])

    # G
    G["G"] = (548, [
        SU([
            ((462, CAP - 78), (438, CAP + 8), (354, CAP + OV_CAP), (284, CAP + OV_CAP)),
            ((284, CAP + OV_CAP), (158, CAP + OV_CAP - 8), (74, CAP * 0.68), (74, Y_MID)),
            ((74, Y_MID), (74, CAP * 0.24), (160, -OV_CAP), (292, -OV_CAP)),
            ((292, -OV_CAP), (382, -OV_CAP + 4), (446, 34), (452, 92)),
        ], scale=0.96),
        SU([((452, 308), (452, 200), (452, 96), (452, 38))], scale=0.92),
        SH_CAP(330, 476, 308, scale=0.74),
    ])

    # H (crossbar subtly above optical center)
    G["H"] = (580, cap_stem(106) + cap_stem(466, flag=False) + [
        serif_bar(426, 506, CAP - 8),
        SH_CAP(108, 466, 372, scale=0.78),
    ])

    # I
    G["I"] = (244, cap_stem(122) + [serif_bar(82, 162, CAP - 8)])

    # J (graceful descending Chancery hook into DESC_CAP!)
    G["J"] = (324, [
        SU([
            ((160, CAP - 10), (206, CAP - 6), (222, CAP - 10), (222, CAP - 54)),
            ((222, CAP - 54), (222, 340), (220, 44), (192, -38)),
            ((192, -38), (166, -108), (104, DESC_CAP - 12), (46, DESC_CAP + 26)),
        ], scale=0.96),
        serif_bar(170, 266, CAP - 8),
    ])

    # K (Signature Chancery Swash K!)
    G["K"] = (534, cap_stem(106) + [
        SU([
            ((468, CAP - 20), (434, CAP + 18), (372, CAP - 10), (310, CAP - 114)),
            ((310, CAP - 114), (242, 468), (178, 360), (114, 318)),
        ], scale=0.84, taper_out=0.22),
        SU([
            ((210, 378), (278, 282), (358, 114), (446, 10)),
            ((446, 10), (472, -12), (502, -4), (520, 22)),
        ], scale=0.96, taper_in=0.20),
    ])

    # L
    G["L"] = (456, cap_stem(106, foot=False) + [
        SU([((78, 4), (196, 2), (336, 4), (424, 24))], scale=0.86 * HV_COMP),
    ])

    # M (subtle apex overshoots + junction thinning at both vertices)
    G["M"] = (690, [
        SU([((92, 6), (106, 240), (126, 500), (144, CAP + 4))], scale=0.90),
        serif_bar(52, 134, 4),
        SU([((148, CAP), (218, 460), (288, 210), (344, 20))], scale=0.94, taper_out=0.18),
        SU([((348, 24), (408, 220), (478, 470), (542, CAP + 4))], scale=0.88, taper_in=0.18),
        SU([((546, CAP), (562, 460), (582, 220), (596, 6))], scale=0.98),
        serif_bar(556, 642, 4),
    ])

    # N
    G["N"] = (576, [
        SU([((102, 6), (102, 260), (102, 490), (102, CAP - 4))], scale=0.90),
        serif_bar(62, 144, 4),
        SU([((64, CAP - 14), (92, CAP + 6), (116, CAP - 2), (142, CAP - 54)),
            ((142, CAP - 54), (242, 440), (356, 220), (464, 6))], scale=0.96, taper_out=0.16),
        SU([((468, 10), (468, 260), (468, 490), (468, CAP - 6))], scale=0.92),
        serif_bar(428, 512, CAP - 6),
    ])

    # O (Kepler oval with exact 2.13% overshoot!)
    G["O"] = (576, [
        broad_nib_oval_yup(288, Y_MID, 216, CAP / 2.0 + OV_CAP - NIB_H * 0.65, NIB_W * 0.96, NIB_H * 0.96, NIB_ANG, SLANT, stress_deg=-3.0),
    ])

    # P (bowl anchored cleanly on Y_LOWER + 28)
    G["P"] = (504, cap_stem(106) + [
        SU([
            ((104, CAP - 12), (266, CAP + 6), (424, CAP - 26), (424, 502)),
            ((424, 502), (424, 344), (274, 294), (112, 304)),
        ], scale=0.94, taper_in=0.10),
    ])

    # Q (O + sweeping Chancery tail dipping cleanly below baseline!)
    G["Q"] = (584, G["O"][1] + [
        SU([((292, 74), (366, 20), (446, -68), (546, -54)),
            ((546, -54), (576, -48), (598, -28), (610, -4))], scale=0.86, taper_in=0.18),
    ])

    # R (P bowl + dynamic sweeping Chancery leg)
    G["R"] = (534, G["P"][1] + [
        SU([
            ((224, 318), (296, 232), (376, 104), (446, 12)),
            ((446, 12), (470, -10), (498, -4), (516, 20)),
        ], scale=0.96, taper_in=0.20),
    ])

    # S (classic golden S-spine with balanced upper/lower counter!)
    G["S"] = (456, [
        SU([
            ((386, CAP - 70), (366, CAP + 4), (298, CAP + OV_CAP), (232, CAP + OV_CAP)),
            ((232, CAP + OV_CAP), (144, CAP + OV_CAP - 4), (92, 608), (92, 534)),
            ((92, 534), (92, 434), (180, 392), (254, 354)),
            ((254, 354), (336, 312), (402, 260), (402, 162)),
            ((402, 162), (402, 56), (318, -OV_CAP), (208, -OV_CAP)),
            ((208, -OV_CAP), (132, -OV_CAP + 4), (78, 22), (56, 86)),
        ], scale=0.94),
    ])

    # T (waving Renaissance crossbar + central stem)
    G["T"] = (516, cap_stem(258, flag=False) + [
        SU([((38, CAP - 42), (76, CAP + 6), (176, CAP - 4), (258, CAP - 4)),
            ((258, CAP - 4), (350, CAP - 4), (424, CAP + 2), (474, CAP + 16))], scale=0.86 * HV_COMP),
    ])

    # U
    G["U"] = (566, [
        SU([
            ((48, CAP - 22), (76, CAP + 12), (100, CAP + 6), (104, CAP - 32)),
            ((104, CAP - 32), (104, 420), (104, 210), (118, 118)),
            ((118, 118), (138, 14), (210, -OV_CAP), (288, -OV_CAP)),
            ((288, -OV_CAP), (382, -OV_CAP + 4), (452, 42), (464, 152)),
            ((464, 152), (472, 240), (472, 460), (472, CAP - 8)),
        ], scale=0.94),
        serif_bar(432, 514, CAP - 6),
    ])

    # V
    G["V"] = (534, [
        SU([((66, CAP - 6), (138, 460), (204, 220), (264, -OV_APEX))], scale=0.98, taper_out=0.16),
        SU([((268, -OV_APEX), (332, 220), (398, 460), (468, CAP - 6))], scale=0.88, taper_in=0.16),
        serif_bar(28, 112, CAP - 4),
        serif_bar(426, 512, CAP - 4),
    ])

    # W
    G["W"] = (748, [
        SU([((58, CAP - 6), (110, 440), (154, 200), (196, -OV_APEX))], scale=0.94, taper_out=0.16),
        SU([((200, -OV_APEX), (254, 210), (308, 450), (362, CAP - 12))], scale=0.84, taper_in=0.16, taper_out=0.14),
        SU([((366, CAP - 12), (420, 440), (474, 200), (526, -OV_APEX))], scale=0.94, taper_in=0.14, taper_out=0.16),
        SU([((530, -OV_APEX), (586, 210), (636, 450), (690, CAP - 6))], scale=0.86, taper_in=0.16),
        serif_bar(22, 100, CAP - 4),
        serif_bar(652, 732, CAP - 4),
    ])

    # X
    G["X"] = (536, [
        SU([((86, CAP - 6), (198, 470), (334, 230), (452, 6))], scale=0.98),
        SU([((446, CAP - 6), (332, 470), (196, 230), (80, 6))], scale=0.84),
        serif_bar(46, 134, CAP - 4),
        serif_bar(404, 492, CAP - 4),
        serif_bar(42, 128, 4),
        serif_bar(406, 496, 4),
    ])

    # Y
    G["Y"] = (516, [
        SU([((70, CAP - 6), (138, 530), (200, 410), (256, 316))], scale=0.96, taper_out=0.16),
        SU([((446, CAP - 6), (382, 530), (318, 410), (260, 316))], scale=0.84, taper_in=0.16),
        SU([line_to_cubic((258, 326), (258, 6))], scale=0.96),
        serif_bar(32, 114, CAP - 4),
        serif_bar(404, 490, CAP - 4),
        serif_bar(214, 304, 4),
    ])

    # Z
    G["Z"] = (504, [
        SU([((64, CAP - 32), (104, CAP + 4), (272, CAP - 4), (442, CAP - 4))], scale=0.84 * HV_COMP),
        SU([((438, CAP - 10), (320, 466), (190, 234), (66, 10))], scale=0.96, taper_in=0.12, taper_out=0.12),
        SU([((64, 8), (228, 2), (358, 4), (448, 30))], scale=0.86 * HV_COMP),
    ])

    # =========================================================================
    # 2. CYRILLIC UPPERCASE (А–Я, Ё)
    # =========================================================================
    G["А"] = G["A"]
    G["В"] = G["B"]
    G["Е"] = G["E"]
    G["Ё"] = (486, G["E"][1] + [dot_cap(196, CAP + 78), dot_cap(316, CAP + 78)])
    G["М"] = G["M"]
    G["Н"] = G["H"]
    G["О"] = G["O"]
    G["Р"] = G["P"]
    G["С"] = G["C"]
    G["Т"] = G["T"]
    G["Х"] = G["X"]

    # Б (Cyrillic Be — arched top roof + low rounded belly up to Y_UPPER - 34)
    G["Б"] = (526, cap_stem(106) + [
        SU([((104, CAP - 12), (248, CAP - 6), (356, CAP - 6), (438, CAP + 12))], scale=0.84 * HV_COMP),
        SU([
            ((108, 392), (288, 404), (438, 352), (438, 192)),
            ((438, 192), (438, 34), (288, -6), (104, 8)),
        ], scale=0.94, taper_in=0.12),
    ])

    # Г (Cyrillic Ge)
    G["Г"] = (446, cap_stem(106) + [
        SU([((104, CAP - 12), (230, CAP - 6), (330, CAP - 6), (402, CAP + 12))], scale=0.82 * HV_COMP),
    ])

    # Д (Cyrillic De — golden roof W/φ, graceful left bowed leg, hanging legs -CAP/φ⁴)
    G["Д"] = (608, [
        SH_CAP(164, 492, CAP - 10, scale=0.80),
        SU([((196, CAP - 14), (190, 440), (156, 180), (104, 14))], scale=0.90),
        SU([line_to_cubic((452, CAP - 12), (452, 12))], scale=0.98),
        SH_CAP(46, 558, 12, scale=0.82),
        # Hanging legs descending strictly to DESC_CAP (-CAP/φ⁴)!
        SU([((66, 12), (60, -36), (48, -74), (32, DESC_CAP))], scale=0.88, taper_out=0.22),
        SU([((538, 12), (538, -36), (530, -74), (518, DESC_CAP))], scale=0.90, taper_out=0.22),
    ])

    # Ж (Cyrillic Zhe — central vertical spine + 4 symmetric balanced calligraphic branches!)
    G["Ж"] = (728, cap_stem(364, flag=False) + [
        serif_bar(326, 402, CAP - 8),
        # Left upper & lower arms
        SU([((106, CAP - 22), (144, CAP + 8), (194, CAP - 28), (242, 466)),
            ((242, 466), (278, 392), (318, 358), (360, 352))], scale=0.86, taper_out=0.20),
        SU([((308, 368), (248, 276), (174, 124), (96, 10)),
            ((96, 10), (74, -8), (52, -2), (38, 18))], scale=0.92, taper_in=0.18),
        # Right upper & lower arms
        SU([((622, CAP - 22), (584, CAP + 8), (534, CAP - 28), (486, 466)),
            ((486, 466), (450, 392), (410, 358), (368, 352))], scale=0.86, taper_out=0.20),
        SU([((420, 368), (480, 276), (554, 124), (632, 10)),
            ((632, 10), (654, -8), (676, -2), (690, 18))], scale=0.94, taper_in=0.18),
    ])

    # З (Cyrillic Ze — upper/lower balanced open bowls!)
    G["З"] = (472, [
        SU([
            ((90, CAP - 76), (138, CAP + 10), (246, CAP + OV_CAP), (308, CAP - 12)),
            ((308, CAP - 12), (376, CAP - 40), (392, 540), (382, 492)),
            ((382, 492), (370, 424), (304, 376), (206, 372)),
        ], scale=0.90),
        SU([
            ((206, 372), (318, 374), (414, 314), (414, 194)),
            ((414, 194), (414, 54), (316, -OV_CAP), (210, -OV_CAP)),
            ((210, -OV_CAP), (130, -OV_CAP + 4), (82, 22), (56, 76)),
        ], scale=0.96, taper_in=0.16),
    ])

    # И (Cyrillic I — two stems + rising Chancery diagonal!)
    G["И"] = (584, cap_stem(106) + cap_stem(470, flag=False) + [
        serif_bar(430, 512, CAP - 8),
        SU([((110, 22), (224, 240), (350, 470), (464, CAP - 18))], scale=0.84, taper_in=0.14, taper_out=0.14),
    ])

    # Й (Cyrillic Short I)
    G["Й"] = (584, G["И"][1] + [breve_mark(288, CAP + 48, is_cap=True)])

    # К (Cyrillic Ka — gentle humanistic bow matching Latin K!)
    G["К"] = (526, cap_stem(106) + [
        SU([
            ((456, CAP - 32), (420, CAP + 14), (356, CAP - 4), (296, CAP - 108)),
            ((296, CAP - 108), (232, 464), (174, 360), (114, 318)),
        ], scale=0.84, taper_out=0.22),
        SU([
            ((214, 374), (288, 276), (348, 120), (438, 10)),
            ((438, 10), (464, -12), (492, -4), (510, 22)),
        ], scale=0.96, taper_in=0.20),
    ])

    # Л (Cyrillic El — graceful bowed calligraphic left leg + monumental right stem!)
    G["Л"] = (548, [
        SU([
            ((190, CAP - 10), (186, 440), (166, 144), (96, 22)),
            ((96, 22), (74, -10), (44, -6), (26, 22)),
        ], scale=0.92),
        SU([((158, CAP - 10), (240, CAP - 10), (350, CAP - 10), (446, CAP - 10))], scale=0.80 * HV_COMP),
        SU([line_to_cubic((446, CAP - 10), (446, 6))], scale=0.98),
        serif_bar(404, 492, 4),
    ])

    # П (Cyrillic Pe)
    G["П"] = (576, cap_stem(106) + cap_stem(466, flag=False) + [
        SH_CAP(104, 470, CAP - 10, scale=0.82),
    ])

    # У (Cyrillic U — graceful sweeping right diagonal with lower curved hook!)
    G["У"] = (518, [
        SU([((72, CAP - 6), (138, 500), (196, 330), (244, 214))], scale=0.94, taper_out=0.16),
        serif_bar(32, 114, CAP - 4),
        SU([
            ((452, CAP - 6), (382, 480), (294, 240), (196, 62)),
            ((196, 62), (154, -10), (96, -14), (56, 24)),
        ], scale=0.92),
        serif_bar(410, 496, CAP - 4),
    ])

    # Ф (Cyrillic Ef — central vertical stem piercing balanced generous bowl!)
    G["Ф"] = (672, cap_stem(336, flag=False) + [
        serif_bar(296, 376, CAP - 8),
        broad_nib_oval_yup(336, 376, 244, 218, NIB_W * 0.90, NIB_H * 0.92, NIB_ANG, SLANT, stress_deg=-3.0),
    ])

    # Ц (Cyrillic Tse — П inverted + hanging tail on bottom-right!)
    G["Ц"] = (604, cap_stem(106, foot=False) + cap_stem(454, flag=False, foot=False) + [
        serif_bar(416, 494, CAP - 8),
        SH_CAP(74, 526, 12, scale=0.82),
        SU([((514, 12), (514, -36), (506, -74), (492, DESC_CAP))], scale=0.86, taper_out=0.32),
    ])

    # Ч (Cyrillic Che — graceful rounded cup meeting straight right stem!)
    G["Ч"] = (534, cap_stem(432, flag=False) + [
        serif_bar(392, 474, CAP - 8),
        SU([
            ((54, CAP - 20), (84, CAP + 10), (104, CAP - 4), (104, CAP - 54)),
            ((104, CAP - 54), (104, 420), (126, 306), (242, 306)),
            ((242, 306), (318, 306), (382, 336), (430, 384)),
        ], scale=0.92),
    ])

    # Ш (Cyrillic Sha — 3 balanced stems + clean base beam!)
    G["Ш"] = (724, cap_stem(102, foot=False) + cap_stem(362, flag=False, foot=False) + cap_stem(622, flag=False, foot=False) + [
        serif_bar(324, 400, CAP - 8),
        serif_bar(584, 662, CAP - 8),
        SH_CAP(72, 652, 12, scale=0.82),
    ])

    # Щ (Cyrillic Shcha — Ш + hanging golden descender tail!)
    G["Щ"] = (750, G["Ш"][1] + [
        SH_CAP(622, 688, 12, scale=0.82),
        SU([((674, 12), (674, -36), (666, -74), (652, DESC_CAP))], scale=0.88, taper_out=0.22),
    ])

    # Ъ (Cyrillic Hard Sign)
    G["Ъ"] = (552, cap_stem(166, flag=False) + [
        SU([((44, CAP - 28), (74, CAP + 6), (132, CAP - 6), (170, CAP - 8))], scale=0.78 * HV_COMP),
        SU([
            ((168, 378), (336, 392), (466, 336), (466, 186)),
            ((466, 186), (466, 34), (328, -6), (166, 8)),
        ], scale=0.94, taper_in=0.12),
    ])

    # Ы (Cyrillic Yery — Ь + companion right stem!)
    G["Ы"] = (684, cap_stem(104) + [
        SU([
            ((106, 378), (272, 392), (398, 336), (398, 186)),
            ((398, 186), (398, 34), (264, -6), (104, 8)),
        ], scale=0.92, taper_in=0.12),
    ] + cap_stem(572, flag=False) + [serif_bar(532, 612, CAP - 8)])

    # Ь (Cyrillic Soft Sign)
    G["Ь"] = (496, cap_stem(106) + [
        SU([
            ((108, 378), (276, 392), (412, 336), (412, 186)),
            ((412, 186), (412, 34), (270, -6), (104, 8)),
        ], scale=0.94, taper_in=0.12),
    ])

    # Э (Cyrillic E — mirrored C + central horizontal tongue!)
    G["Э"] = (512, [
        SU([
            ((64, CAP - 76), (92, CAP + 8), (172, CAP + OV_CAP), (238, CAP + OV_CAP)),
            ((238, CAP + OV_CAP), (362, CAP + OV_CAP - 8), (438, CAP * 0.68), (438, Y_MID)),
            ((438, Y_MID), (438, CAP * 0.24), (356, -OV_CAP), (228, -OV_CAP)),
            ((228, -OV_CAP), (154, -OV_CAP + 4), (96, 24), (58, 72)),
        ], scale=0.96),
        SH_CAP(188, 434, Y_MID + 14, scale=0.76),
    ])

    # Ю (Cyrillic Yu — vertical stem + horizontal bridge + generous Kepler oval!)
    G["Ю"] = (728, cap_stem(102) + [
        SH_CAP(104, 240, Y_MID + 8, scale=0.78),
        broad_nib_oval_yup(468, Y_MID, 192, CAP / 2.0 + OV_CAP - NIB_H * 0.65, NIB_W * 0.94, NIB_H * 0.94, NIB_ANG, SLANT, stress_deg=-3.0),
    ])

    # Я (Cyrillic Ya — reversed bowl floor strictly at Y_LOWER = CAP/φ² + sweeping left leg!)
    G["Я"] = (534, cap_stem(422, flag=False) + [
        serif_bar(382, 464, CAP - 8),
        SU([
            ((418, CAP - 12), (256, CAP + 6), (94, CAP - 28), (94, 484)),
            ((94, 484), (94, 318), (248, Y_LOWER - 8), (418, Y_LOWER)),
        ], scale=0.92, taper_in=0.10),
        SU([
            ((286, Y_LOWER + 4), (222, 184), (156, 76), (86, 8)),
            ((86, 8), (62, -10), (34, -4), (16, 20)),
        ], scale=0.94, taper_in=0.18),
    ])

    # =========================================================================
    # 3. LATIN LOWERCASE (a–z) — Aristocratic Chancery Italic!
    # =========================================================================
    # a (Chancery almond oval + stem with exit tick)
    G["a"] = (324, almond_low(152, Y_XMID, 102, ry_low) + low_stem(256, entry=False))

    # b (Tall flagged ascender + almond bowl)
    G["b"] = (336, asc_stem(84, exit_tick=False, flag_right=False) + almond_low(188, Y_XMID, 102, ry_low))

    # c
    G["c"] = (284, [
        SL([
            ((264, X_H - 46), (242, X_H + 6), (202, X_H + OV_X), (168, X_H + OV_X)),
            ((168, X_H + OV_X), (96, X_H + OV_X - 4), (54, X_H * 0.68), (54, Y_XMID)),
            ((54, Y_XMID), (54, 46), (104, -OV_X), (182, -OV_X)),
            ((182, -OV_X), (224, -OV_X + 2), (258, 16), (282, 44)),
        ], scale=0.92),
    ])

    # d (almond bowl + tall regal Chancery ascender with top right flag!)
    G["d"] = (336, almond_low(152, Y_XMID, 102, ry_low) + asc_stem(258, flag_right=True))

    # e (Chancery oval + crisp tilted crossbar)
    G["e"] = (306, [
        SL([
            ((256, X_H - 134), (264, X_H - 18), (200, X_H + OV_X), (158, X_H + OV_X)),
            ((158, X_H + OV_X), (82, X_H + OV_X - 4), (52, X_H * 0.68), (52, Y_XMID - 6)),
            ((52, Y_XMID - 6), (52, 22), (104, -OV_X), (182, -OV_X)),
            ((182, -OV_X), (230, -OV_X + 2), (266, 18), (294, 48)),
        ], scale=0.92),
        SL([line_to_cubic((58, X_H - 146), (256, X_H - 120))], scale=0.66 * HV_COMP, bloom=0.0),
    ])

    # f (tall sweeping Chancery arch + full descender + crossbar!)
    G["f"] = (248, [
        SL([
            ((260, CAP - 34), (240, CAP + 10), (194, CAP + 12), (166, CAP - 38)),
            ((166, CAP - 38), (138, 480), (124, 140), (102, -96)),
            ((102, -96), (90, DESC - 6), (52, DESC - 16), (18, DESC + 18)),
        ], scale=0.94),
        SH_LOW(36, 224, X_H - 10, scale=0.74),
    ])

    # g (Single-story Chancery italic g — almond bowl + sweeping golden descender!)
    G["g"] = (328, almond_low(152, Y_XMID, 102, ry_low) + [
        SL([
            ((256, X_H - 12), (256, 160), (256, -54), (218, DESC + 24)),
            ((218, DESC + 24), (184, DESC - 12), (116, DESC - 10), (86, DESC + 26)),
        ], scale=0.94),
    ])

    # h (Tall ascender + golden Chancery branching arch!)
    G["h"] = (344, asc_stem(84, exit_tick=False, flag_right=False) + [arch_branch(84, 84 + W_N)])

    # i
    G["i"] = (170, low_stem(78) + [dot_low(82, DOT_Y)])

    # j (descender hook + diamond dot!)
    G["j"] = (182, [
        SL([
            ((78, X_H - 22), (96, X_H + 4), (112, X_H - 4), (112, X_H - 36)),
            ((112, X_H - 36), (112, 130), (110, -68), (82, DESC + 22)),
            ((82, DESC + 22), (62, DESC - 10), (22, DESC - 10), (-4, DESC + 22)),
        ], scale=0.94),
        dot_low(114, DOT_Y),
    ])

    # k (Tall ascender + graceful Chancery upper curl & lower kick!)
    G["k"] = (322, asc_stem(84, exit_tick=False, flag_right=False) + [
        SL([((268, X_H - 12), (242, X_H + 8), (178, 250), (90, 174))], scale=0.82, taper_out=0.22),
        SL([((144, 214), (192, 148), (236, 62), (272, 6)),
            ((272, 6), (284, -8), (304, -4), (318, 16))], scale=0.92, taper_in=0.20),
    ])

    # l (Tall regal ascender with Chancery flag + exit tick!)
    G["l"] = (178, asc_stem(80, flag_right=True))

    # m (Two crisp golden arches!)
    G["m"] = (514, low_stem(78, exit_tick=False) + [
        arch_branch(78, 78 + 184, exit_tick=False),
        arch_branch(78 + 184, 78 + 368, exit_tick=True),
    ])

    # n
    G["n"] = (340, low_stem(78, exit_tick=False) + [arch_branch(78, 78 + W_N)])

    # o
    G["o"] = (318, almond_low(159, Y_XMID, 106, ry_low, scale=0.94))

    # p (Descender stem + almond bowl!)
    G["p"] = (336, [
        SL([
            ((46, X_H - 22), (66, X_H + 4), (82, X_H - 4), (82, X_H - 36)),
            ((82, X_H - 36), (82, 110), (82, -88), (78, DESC + 18)),
            ((78, DESC + 18), (66, DESC - 8), (36, DESC - 6), (20, DESC + 16)),
        ], scale=0.96),
    ] + almond_low(190, Y_XMID, 102, ry_low))

    # q (almond bowl + descender stem with subtle right foot!)
    G["q"] = (332, almond_low(152, Y_XMID, 102, ry_low) + [
        SL([
            ((256, X_H - 8), (256, 130), (256, -88), (256, DESC + 14)),
            ((256, DESC + 14), (268, DESC - 8), (294, DESC - 4), (310, DESC + 16)),
        ], scale=0.96),
    ])

    # r
    G["r"] = (238, low_stem(82, exit_tick=True) + [
        SL([((84, X_H * INV_PHI), (112, X_H - 12), (168, X_H + 10), (218, X_H - 18))], scale=0.84, taper_in=0.22),
    ])

    # s
    G["s"] = (260, [
        SL([
            ((232, X_H - 36), (214, X_H + 4), (178, X_H + OV_X), (144, X_H + OV_X)),
            ((144, X_H + OV_X), (94, X_H + OV_X - 2), (66, 294), (66, 256)),
            ((66, 256), (66, 204), (116, 186), (156, 168)),
            ((156, 168), (204, 146), (238, 118), (238, 74)),
            ((238, 74), (238, 22), (190, -OV_X), (124, -OV_X)),
            ((124, -OV_X), (82, -OV_X + 2), (54, 12), (42, 46)),
        ], scale=0.95),
    ])

    # t (rises to X_H + (CAP-X_H)/φ² ~ 478 + crisp crossbar + curved foot!)
    G["t"] = (224, [
        SL([
            ((112, 476), (112, 330), (110, 120), (114, 30)),
            ((114, 30), (118, -6), (148, -10), (186, 4)),
            ((186, 4), (200, 10), (212, 22), (222, 34)),
        ], scale=0.94),
        SH_LOW(38, 206, X_H - 6, scale=0.72),
    ])

    # u (inverted Chancery arch + right stem with exit tick!)
    G["u"] = (340, [
        SL([
            ((42, X_H - 22), (64, X_H + 4), (78, X_H - 4), (78, X_H - 44)),
            ((78, X_H - 44), (78, 110), (88, -6), (156, -OV_X)),
            ((156, -OV_X), (214, -OV_X + 4), (256, 70), (266, 152)),
        ], scale=0.92, taper_out=0.20),
    ] + low_stem(268, entry=False, exit_tick=True))

    # v
    G["v"] = (306, [
        SL([((34, X_H - 22), (56, X_H + 4), (72, X_H - 6), (92, 240)),
            ((92, 240), (118, 134), (140, 44), (154, -OV_X))], scale=0.94, taper_out=0.16),
        SL([((158, -OV_X), (194, 88), (236, 214), (274, X_H - 4))], scale=0.84, taper_in=0.16),
    ])

    # w
    G["w"] = (468, [
        SL([((34, X_H - 22), (54, X_H + 4), (68, X_H - 6), (86, 240)),
            ((86, 240), (108, 134), (128, 44), (140, -OV_X))], scale=0.92, taper_out=0.16),
        SL([((144, -OV_X), (176, 94), (208, 218), (234, X_H - 8))], scale=0.82, taper_in=0.16, taper_out=0.14),
        SL([((238, X_H - 8), (266, 218), (294, 94), (324, -OV_X))], scale=0.92, taper_in=0.14, taper_out=0.16),
        SL([((328, -OV_X), (362, 94), (398, 218), (432, X_H - 4))], scale=0.82, taper_in=0.16),
    ])

    # x
    G["x"] = (308, [
        SL([((66, X_H - 4), (124, 240), (196, 108), (252, 4))], scale=0.94),
        SL([((252, X_H - 4), (192, 240), (120, 108), (58, 4))], scale=0.82),
    ])

    # y (Chancery cup + golden sweeping descender!)
    G["y"] = (324, [
        SL([
            ((30, X_H - 24), (52, X_H + 4), (68, X_H - 6), (68, X_H - 48)),
            ((68, X_H - 48), (68, 48), (108, -OV_X), (166, -2)),
            ((166, -2), (220, 4), (256, 114), (268, X_H - 12)),
        ], scale=0.90),
        SL([
            ((268, X_H - 12), (268, 160), (266, -58), (218, DESC + 22)),
            ((218, DESC + 22), (176, DESC - 12), (112, DESC - 10), (80, DESC + 24)),
        ], scale=0.94),
    ])

    # z
    G["z"] = (288, [
        SL([((52, X_H - 22), (76, X_H + 4), (168, X_H - 2), (250, X_H - 2))], scale=0.84 * HV_COMP),
        SL([((246, X_H - 8), (180, 232), (116, 114), (48, 8))], scale=0.96, taper_in=0.10, taper_out=0.10),
        SL([((46, 6), (138, 0), (212, 2), (264, 22))], scale=0.86 * HV_COMP),
    ])

    # =========================================================================
    # 4. CYRILLIC LOWERCASE (а–я, ё) — Authentic Russian Chancery!
    # =========================================================================
    G["а"] = G["a"]
    G["е"] = G["e"]
    G["ё"] = (306, G["e"][1] + [dot_low(116, DOT_Y - 12, scale=0.82), dot_low(210, DOT_Y - 12, scale=0.82)])
    G["о"] = G["o"]
    G["р"] = G["p"]
    G["с"] = G["c"]
    G["у"] = G["y"]
    G["х"] = G["x"]

    # б (Iconic Russian calligraphic Be — almond bowl + flame ascender sweeping right at Cap!)
    G["б"] = (336, almond_low(164, Y_XMID, 104, ry_low) + [
        SL([
            ((66, Y_XMID + 26), (56, 360), (96, 560), (192, 650)),
            ((192, 650), (242, 694), (294, CAP - 4), (326, CAP + 8)),
        ], scale=0.90),
    ])

    # в (Chancery Cyrillic Ve — crisp double-bowl curve!)
    G["в"] = (324, low_stem(78, exit_tick=False) + [
        SL([
            ((78, X_H - 6), (164, X_H + 6), (250, X_H - 12), (250, 266)),
            ((250, 266), (250, 206), (176, 180), (84, 180)),
        ], scale=0.90, taper_in=0.10),
        SL([
            ((84, 180), (192, 186), (278, 158), (278, 86)),
            ((278, 86), (278, 14), (190, -8), (78, 6)),
        ], scale=0.94, taper_in=0.12),
    ])

    # г (Cyrillic Ge — crisp readable Chancery г with graceful curved top arm!)
    G["г"] = (242, low_stem(82, exit_tick=True) + [
        SL([((80, X_H - 6), (138, X_H + 4), (192, X_H + 4), (226, X_H - 26))], scale=0.82 * HV_COMP),
    ])

    # д (Classic Russian italic 'g'-like Chancery д — universal & unmistakable!)
    G["д"] = G["g"]

    # ж (Cyrillic lowercase Zhe — central stem + 4 sleek balanced branches!)
    G["ж"] = (446, low_stem(223, entry=False, exit_tick=False) + [
        SL([((66, X_H - 16), (92, X_H + 6), (132, 266), (218, 174))], scale=0.88, taper_out=0.20),
        SL([((188, 178), (146, 130), (98, 56), (56, 6)),
            ((56, 6), (42, -6), (28, -2), (18, 12))], scale=0.92, taper_in=0.18),
        SL([((380, X_H - 16), (354, X_H + 6), (314, 266), (228, 174))], scale=0.88, taper_out=0.20),
        SL([((258, 178), (300, 130), (348, 56), (390, 6)),
            ((390, 6), (404, -6), (418, -2), (428, 12))], scale=0.94, taper_in=0.18),
    ])

    # з (Cyrillic lowercase Ze)
    G["з"] = (272, [
        SL([
            ((56, X_H - 38), (84, X_H + 6), (144, X_H + OV_X), (184, X_H - 6)),
            ((184, X_H - 6), (222, X_H - 22), (232, 266), (226, 238)),
            ((226, 238), (218, 200), (178, 178), (124, 176)),
        ], scale=0.86),
        SL([
            ((124, 176), (192, 178), (246, 146), (246, 88)),
            ((246, 88), (246, 22), (188, -OV_X), (124, -OV_X)),
            ((124, -OV_X), (80, -OV_X + 2), (52, 12), (38, 42)),
        ], scale=0.92, taper_in=0.16),
    ])

    # и (Cyrillic lowercase I — crisp Chancery stems + light rising diagonal!)
    G["и"] = (346, low_stem(78, exit_tick=False) + [
        SL([((82, 16), (142, 124), (206, 240), (264, X_H - 14))], scale=0.76, taper_in=0.16, taper_out=0.16),
    ] + low_stem(268, entry=False, exit_tick=True))

    # й (Cyrillic Short I)
    G["й"] = (346, G["и"][1] + [breve_mark(174, X_H + 54, is_cap=False)])

    # к (Cyrillic lowercase Ka)
    G["к"] = (318, low_stem(80, exit_tick=False) + [
        SL([((264, X_H - 10), (238, X_H + 8), (176, 250), (86, 172))], scale=0.82, taper_out=0.22),
        SL([((142, 212), (190, 146), (232, 60), (268, 6)),
            ((268, 6), (280, -8), (300, -4), (314, 16))], scale=0.92, taper_in=0.20),
    ])

    # л (Cyrillic lowercase El — curved Chancery left leg + right stem with exit tick!)
    G["л"] = (344, [
        SL([
            ((122, X_H - 6), (118, 212), (104, 68), (64, 12)),
            ((64, 12), (50, -6), (32, -4), (20, 14)),
        ], scale=0.90),
        SH_LOW(120, 266, X_H - 6, scale=0.78),
    ] + low_stem(266, entry=False, exit_tick=True))

    # м (Cyrillic lowercase Em — graceful humanist M!)
    G["м"] = (424, low_stem(78, exit_tick=False) + [
        SL([((82, X_H - 8), (128, 226), (174, 108), (212, 20))], scale=0.90, taper_out=0.18),
        SL([((216, 22), (258, 114), (304, 230), (344, X_H - 8))], scale=0.80, taper_in=0.18),
    ] + low_stem(346, entry=False, exit_tick=True))

    # н (Cyrillic lowercase En — crisp Chancery н with golden crossbar!)
    G["н"] = (342, low_stem(78, exit_tick=False) + low_stem(266, entry=False, exit_tick=True) + [
        SH_LOW(80, 266, X_H * 0.54, scale=0.74),
    ])

    # п (Cyrillic lowercase Pe — clear humanist Chancery п, unmistakable from n!)
    G["п"] = (342, low_stem(78, exit_tick=False) + low_stem(266, entry=False, exit_tick=True) + [
        SH_LOW(76, 270, X_H - 6, scale=0.80),
    ])

    # т (Cyrillic lowercase Te — clean calligraphic arched top bar with serif drops + central stem!)
    G["т"] = (314, low_stem(157, entry=False, exit_tick=True) + [
        SL([((32, X_H - 38), (52, X_H + 6), (156, X_H - 2), (244, X_H - 2)),
            ((244, X_H - 2), (268, X_H - 2), (286, X_H + 4), (294, X_H - 36))], scale=0.84 * HV_COMP),
    ])

    # ф (Cyrillic lowercase Ef — ascender+descender stem piercing generous double bowl!)
    G["ф"] = (472, [
        SL([
            ((216, CAP - 128), (230, CAP - 110), (236, CAP - 116), (236, CAP - 148)),
            ((236, CAP - 148), (236, 160), (236, -90), (232, DESC + 18)),
            ((232, DESC + 18), (220, DESC - 8), (192, DESC - 6), (176, DESC + 16)),
        ], scale=0.94),
        broad_nib_oval_yup(236, Y_XMID, 178, ry_low, LW * 0.88, LH * 0.90, NIB_ANG, SLANT, stress_deg=-3.0),
    ])

    # ц (Cyrillic lowercase Tse)
    G["ц"] = (368, low_stem(78, exit_tick=False) + low_stem(266, entry=False, exit_tick=False) + [
        SH_LOW(74, 318, 8, scale=0.78),
        SL([((308, 8), (308, -22), (302, -46), (292, DESC_LOW_LEG))], scale=0.84, taper_out=0.32),
    ])

    # ч (Cyrillic lowercase Che)
    G["ч"] = (324, [
        SL([
            ((38, X_H - 22), (62, X_H + 4), (78, X_H - 6), (78, X_H - 42)),
            ((78, X_H - 42), (78, 198), (94, 134), (160, 134)),
            ((160, 134), (206, 134), (238, 152), (256, 178)),
        ], scale=0.90),
    ] + low_stem(256, entry=False, exit_tick=True))

    # ш (Cyrillic lowercase Sha — harmonized with м/п rhythm!)
    G["ш"] = (452, low_stem(74, exit_tick=False) + low_stem(224, entry=False, exit_tick=False) + low_stem(374, entry=False, exit_tick=False) + [
        SH_LOW(70, 382, 8, scale=0.78),
    ])

    # щ (Cyrillic lowercase Shcha)
    G["щ"] = (476, G["ш"][1] + [
        SH_LOW(374, 426, 8, scale=0.78),
        SL([((416, 8), (416, -22), (410, -46), (400, DESC_LOW_LEG))], scale=0.86, taper_out=0.24),
    ])

    # ъ (Cyrillic lowercase Hard Sign)
    G["ъ"] = (356, low_stem(116, entry=False, exit_tick=False) + [
        SL([((38, X_H - 20), (58, X_H + 4), (94, X_H - 4), (120, X_H - 6))], scale=0.78 * HV_COMP),
        SL([
            ((118, 196), (226, 204), (306, 170), (306, 92)),
            ((306, 92), (306, 16), (218, -8), (114, 6)),
        ], scale=0.92, taper_in=0.12),
    ])

    # ы (Cyrillic lowercase Yery)
    G["ы"] = (476, low_stem(76, exit_tick=False) + [
        SL([
            ((78, 196), (184, 204), (264, 170), (264, 92)),
            ((264, 92), (264, 16), (178, -8), (74, 6)),
        ], scale=0.92, taper_in=0.12),
    ] + low_stem(392, entry=False, exit_tick=True))

    # ь (Cyrillic lowercase Soft Sign)
    G["ь"] = (316, low_stem(78, exit_tick=False) + [
        SL([
            ((80, 196), (188, 204), (268, 170), (268, 92)),
            ((268, 92), (268, 16), (182, -8), (76, 6)),
        ], scale=0.92, taper_in=0.12),
    ])

    # э (Cyrillic lowercase E)
    G["э"] = (284, [
        SL([
            ((36, X_H - 46), (62, X_H + 6), (104, X_H + OV_X), (140, X_H + OV_X)),
            ((140, X_H + OV_X), (208, X_H + OV_X - 4), (242, X_H * 0.68), (242, Y_XMID)),
            ((242, Y_XMID), (242, 46), (194, -OV_X), (124, -OV_X)),
            ((124, -OV_X), (84, -OV_X + 2), (54, 16), (32, 44)),
        ], scale=0.92),
        SH_LOW(92, 240, Y_XMID + 8, scale=0.72),
    ])

    # ю (Cyrillic lowercase Yu)
    G["ю"] = (454, low_stem(76, exit_tick=False) + [
        SH_LOW(78, 168, Y_XMID + 6, scale=0.74),
    ] + almond_low(284, Y_XMID, 108, ry_low, scale=0.90))

    # я (Cyrillic lowercase Ya — brighter open bowl + sweeping Chancery kick!)
    G["я"] = (324, low_stem(250, entry=False, exit_tick=True) + [
        SL([
            ((248, X_H - 6), (144, X_H + 4), (56, X_H - 16), (56, 244)),
            ((56, 244), (56, 162), (138, 134), (248, 140)),
        ], scale=0.90, taper_in=0.10),
        SL([
            ((166, 142), (126, 94), (86, 40), (46, 4)),
            ((46, 4), (32, -8), (16, -4), (6, 12)),
        ], scale=0.92, taper_in=0.18),
    ])

    # =========================================================================
    # 5. NUMERALS (0–9) — Refined Calligraphic Hybrid Lining Figures (H = 660)
    # =========================================================================
    NH = 660.0
    G["0"] = (472, [broad_nib_oval_yup(236, NH / 2.0, 168, NH / 2.0 + 12 - NIB_H * 0.6, NIB_W * 0.90, NIB_H * 0.90, NIB_ANG, SLANT, stress_deg=-3.0)])
    G["1"] = (320, [
        SU([((74, NH - 126), (132, NH - 72), (178, NH - 26), (196, NH + 4)),
            ((196, NH + 4), (196, 420), (196, 180), (196, 6))], scale=0.94),
        serif_bar(112, 282, 4, scale=0.58),
    ])
    G["2"] = (440, [
        SU([
            ((72, NH - 118), (108, NH + 12), (218, NH + 18), (294, NH - 12)),
            ((294, NH - 12), (356, NH - 38), (376, 514), (366, 454)),
            ((366, 454), (348, 344), (222, 186), (62, 12)),
        ], scale=0.92),
        SU([((58, 10), (192, 4), (312, 6), (392, 26))], scale=0.84 * HV_COMP),
    ])
    G["3"] = (434, [
        SU([
            ((86, NH - 88), (128, NH + 10), (224, NH + 14), (288, NH - 12)),
            ((288, NH - 12), (346, NH - 38), (358, 514), (348, 466)),
            ((348, 466), (336, 404), (274, 360), (186, 356)),
        ], scale=0.88),
        SU([
            ((186, 356), (292, 358), (382, 302), (382, 184)),
            ((382, 184), (382, 48), (292, -14), (188, -14)),
            ((188, -14), (118, -14), (74, 16), (52, 64)),
        ], scale=0.94, taper_in=0.16),
    ])
    G["4"] = (474, [
        SU([((316, NH + 6), (220, 480), (116, 318), (48, 210))], scale=1.04),
        SH_CAP(46, 434, 206, scale=0.84),
        SU([line_to_cubic((322, NH), (322, 6))], scale=0.96),
        serif_bar(276, 370, 4, scale=0.56),
    ])
    G["5"] = (434, [
        SU([((122, NH - 8), (242, NH - 4), (328, NH - 4), (388, NH + 12))], scale=0.82 * HV_COMP),
        SU([((122, NH - 10), (112, 530), (104, 436), (98, 370))], scale=0.86),
        SU([
            ((98, 370), (166, 404), (266, 408), (330, 360)),
            ((330, 360), (386, 316), (398, 240), (392, 174)),
            ((392, 174), (384, 54), (294, -14), (188, -14)),
            ((188, -14), (116, -14), (72, 18), (52, 66)),
        ], scale=0.94),
    ])
    G["6"] = (448, [
        SU([
            ((366, NH - 26), (272, NH + 24), (144, NH - 34), (92, 424)),
            ((92, 424), (58, 294), (62, 140), (96, 68)),
            ((96, 68), (132, -8), (222, -16), (296, 8)),
            ((296, 8), (366, 32), (396, 118), (392, 206)),
            ((392, 206), (386, 304), (316, 376), (226, 376)),
            ((226, 376), (148, 376), (96, 336), (78, 272)),
        ], scale=0.92),
    ])
    G["7"] = (428, [
        SU([((58, NH - 40), (94, NH + 8), (246, NH - 2), (392, NH - 2))], scale=0.84 * HV_COMP),
        SU([((388, NH - 8), (312, 456), (218, 210), (136, -12))], scale=0.94, taper_in=0.14),
    ])
    G["8"] = (448, [
        SU([
            ((226, 360), (138, 396), (94, 464), (100, 536)),
            ((100, 536), (106, 616), (170, NH + 14), (238, NH + 14)),
            ((238, NH + 14), (314, NH + 14), (368, 608), (362, 526)),
            ((362, 526), (356, 452), (304, 396), (226, 360)),
        ], scale=0.86),
        SU([
            ((226, 360), (326, 320), (388, 250), (386, 162)),
            ((386, 162), (384, 52), (308, -14), (218, -14)),
            ((218, -14), (124, -14), (66, 56), (68, 158)),
            ((68, 158), (70, 250), (132, 320), (226, 360)),
        ], scale=0.92),
    ])
    G["9"] = (448, [
        SU([
            ((82, 22), (176, -24), (304, 34), (356, 236)),
            ((356, 236), (390, 366), (386, 520), (352, 592)),
            ((352, 592), (316, NH + 8), (226, NH + 16), (152, NH - 8)),
            ((152, NH - 8), (82, NH - 32), (52, 542), (56, 454)),
            ((56, 454), (62, 356), (132, 284), (222, 284)),
            ((222, 284), (300, 284), (352, 324), (370, 388)),
        ], scale=0.92),
    ])

    # =========================================================================
    # 6. PUNCTUATION & EDITORIAL SYMBOLS
    # =========================================================================
    G[" "] = (224, [])
    G["."] = (176, [dot_punct(88, 26)])
    G[","] = (176, [SL([((88, 46), (98, 18), (84, -36), (42, -86))], scale=0.96, taper_out=0.35)])
    G[":"] = (180, [dot_punct(90, 26), dot_punct(90, X_H - 36)])
    G[";"] = (180, [dot_punct(90, X_H - 36), SL([((88, 46), (98, 18), (84, -36), (42, -86))], scale=0.96, taper_out=0.35)])
    G["!"] = (196, [SU([((98, CAP - 8), (98, 480), (98, 280), (96, 136))], scale=0.94, taper_out=0.38), dot_punct(94, 26)])
    G["?"] = (360, [
        SU([
            ((66, CAP - 110), (96, CAP + 10), (192, CAP + 16), (258, CAP - 16)),
            ((258, CAP - 16), (316, CAP - 46), (322, 536), (294, 466)),
            ((294, 466), (264, 396), (186, 336), (176, 224)),
            ((176, 224), (174, 196), (174, 168), (174, 146)),
        ], scale=0.92, taper_out=0.32),
        dot_punct(174, 26),
    ])
    G["-"] = (240, [SH_LOW(44, 196, Y_XMID + 28, scale=0.82)])
    G["–"] = (368, [SH_LOW(44, 324, Y_XMID + 28, scale=0.80)])
    G["—"] = (560, [SH_LOW(44, 516, Y_XMID + 28, scale=0.78)])
    G["'"] = (144, [SL([((76, CAP - 12), (82, CAP - 56), (72, CAP - 116), (48, CAP - 162))], scale=0.82, taper_out=0.40)])
    G['"'] = (242, [
        SL([((74, CAP - 12), (80, CAP - 56), (70, CAP - 116), (46, CAP - 162))], scale=0.80, taper_out=0.40),
        SL([((168, CAP - 12), (174, CAP - 56), (164, CAP - 116), (140, CAP - 162))], scale=0.80, taper_out=0.40),
    ])
    G["«"] = (352, [
        SL([((166, 276), (124, 226), (82, 192), (54, 174)), ((54, 174), (82, 156), (124, 122), (166, 72))], scale=0.78),
        SL([((288, 276), (246, 226), (204, 192), (176, 174)), ((176, 174), (204, 156), (246, 122), (288, 72))], scale=0.78),
    ])
    G["»"] = (352, [
        SL([((64, 276), (106, 226), (148, 192), (176, 174)), ((176, 174), (148, 156), (106, 122), (64, 72))], scale=0.78),
        SL([((186, 276), (228, 226), (270, 192), (298, 174)), ((298, 174), (270, 156), (228, 122), (186, 72))], scale=0.78),
    ])
    G["("] = (232, [SU([((196, CAP + 24), (110, 512), (76, 240), (112, 36)), ((112, 36), (126, -42), (156, -118), (196, -172))], scale=0.78)])
    G[")"] = (232, [SU([((36, CAP + 24), (122, 512), (156, 240), (120, 36)), ((120, 36), (106, -42), (76, -118), (36, -172))], scale=0.78)])
    G["/"] = (336, [SU([line_to_cubic((296, CAP + 24), (40, -140))], scale=0.78)])
    G["·"] = (196, [dot_punct(98, Y_XMID + 28, scale=1.22)])
    G["φ"] = (448, [
        broad_nib_oval_yup(224, Y_XMID + 4, 154, ry_low + 8, LW * 0.90, LH * 0.90, NIB_ANG, SLANT, stress_deg=-3.0),
        SL([((268, 520), (242, 340), (206, 40), (184, DESC + 12))], scale=0.90),
    ])
    G["№"] = (694, G["N"][1] + [
        broad_nib_oval_yup(606, 518, 66, 86, LW * 0.72, LH * 0.72, NIB_ANG, SLANT, stress_deg=-3.0),
        SH_LOW(538, 672, 384, scale=0.68),
    ])

    return G


# ---------------------------------------------------------------------------
# Comprehensive Bilingual OpenType Kerning Table (1000 UPM)
# ---------------------------------------------------------------------------
def build_phi_chancery_kerning() -> Dict[Tuple[str, str], int]:
    return {
        # Latin Upper-Upper
        ("A", "V"): -76, ("A", "W"): -64, ("A", "Y"): -78, ("A", "T"): -72, ("A", "O"): -24, ("A", "C"): -24,
        ("V", "A"): -76, ("W", "A"): -64, ("Y", "A"): -78, ("T", "A"): -72, ("F", "A"): -62, ("P", "A"): -68,
        ("L", "T"): -56, ("L", "V"): -62, ("L", "Y"): -68, ("L", "O"): -24,
        # Latin Upper-Lower
        ("K", "a"): -18, ("K", "o"): -22, ("K", "e"): -20, ("K", "u"): -16,
        ("T", "a"): -68, ("T", "e"): -66, ("T", "o"): -68, ("T", "r"): -54, ("T", "u"): -52, ("T", "y"): -44,
        ("V", "a"): -64, ("V", "e"): -62, ("V", "o"): -64, ("W", "a"): -54, ("W", "e"): -52, ("W", "o"): -54,
        ("Y", "a"): -72, ("Y", "e"): -68, ("Y", "o"): -72, ("F", "a"): -56, ("F", "e"): -52, ("F", "o"): -54,
        ("P", "a"): -54, ("P", "e"): -48, ("P", "o"): -50, ("A", "v"): -28, ("A", "w"): -24, ("A", "y"): -28,
        # Latin Lower-Lower
        ("a", "v"): -16, ("a", "y"): -16, ("f", "i"): 10, ("f", "l"): 12, ("f", "o"): 10, ("f", "a"): 6, ("f", "e"): 8,
        ("r", "a"): -20, ("r", "e"): -14, ("r", "o"): -16, ("r", "c"): -14, ("r", "d"): -14,
        ("v", "a"): -22, ("v", "e"): -18, ("v", "o"): -20, ("w", "a"): -18, ("w", "e"): -16, ("w", "o"): -16,
        ("y", "a"): -20, ("y", "e"): -16, ("y", "o"): -18,
        # Cyrillic Upper-Upper
        ("А", "Т"): -72, ("А", "У"): -64, ("А", "О"): -24, ("А", "С"): -24, ("А", "Д"): -26,
        ("Г", "А"): -66, ("Г", "О"): -28, ("Д", "А"): -34, ("О", "Д"): -18, ("Я", "Д"): -14,
        ("Т", "А"): -72, ("Т", "О"): -32, ("У", "А"): -72, ("У", "О"): -34, ("Р", "А"): -68, ("Ф", "А"): -34,
        # Cyrillic Upper-Lower
        ("К", "а"): -18, ("К", "о"): -22, ("К", "е"): -20, ("К", "у"): -16,
        ("Г", "а"): -64, ("Г", "е"): -62, ("Г", "о"): -64, ("Г", "у"): -54, ("Г", "р"): -48, ("Г", "и"): -40,
        ("Т", "а"): -68, ("Т", "е"): -66, ("Т", "о"): -68, ("Т", "у"): -56, ("Т", "р"): -54, ("Т", "и"): -42,
        ("У", "а"): -68, ("У", "е"): -64, ("У", "о"): -68, ("У", "р"): -48, ("У", "и"): -40,
        ("Р", "а"): -54, ("Р", "е"): -48, ("Р", "о"): -50, ("Р", "у"): -38,
        ("Д", "а"): -18, ("Д", "о"): -18, ("Д", "е"): -16, ("П", "а"): -14, ("Л", "а"): -14,
        # Cyrillic Lower-Lower
        ("г", "а"): -22, ("г", "е"): -18, ("г", "о"): -20, ("г", "д"): -16,
        ("т", "а"): -18, ("т", "е"): -16, ("т", "о"): -18,
        ("д", "у"): 14, ("у", "р"): 10, ("у", "а"): -18, ("у", "е"): -16, ("у", "о"): -18,
        ("р", "а"): -14, ("р", "е"): -12, ("р", "о"): -14,
        # Punctuation
        ("A", ","): -48, ("A", "."): -48, ("А", ","): -48, ("А", "."): -48,
        ("T", "."): -64, ("T", ","): -64, ("Т", "."): -64, ("Т", ","): -64,
        ("V", "."): -72, ("V", ","): -72, ("Y", "."): -74, ("Y", ","): -74,
        ("У", "."): -68, ("У", ","): -68, ("Г", "."): -68, ("Г", ","): -68,
        ("r", "."): -34, ("r", ","): -34, ("г", "."): -36, ("г", ","): -36,
        ("v", "."): -32, ("y", "."): -32, ("у", "."): -32,
    }
