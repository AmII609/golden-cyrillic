"""
Cyrillic Capital DNA Prototypes (Styles 01–03): А, О, Д, Я.

All three variants share the exact Golden Ratio structural skeleton:
  - Vertical metric bands:  φ⁻² : φ⁻³ : φ⁻²  (0.382 : 0.236 : 0.382 = 1.0)
  - Shared horizontal cut:  А crossbar and Я bowl base align on H / φ²
  - Optical overshoot (О):  H / φ⁸ ≈ 2.13%
  - Д roof proportion:      W / φ = 0.618 · W
  - Д hanging legs:         −H / φ⁴ = −0.146 · H
"""

from __future__ import annotations

import math
from typing import Callable, List

from .math_phi import (
    ANGLE_BROAD_DEG,
    BASELINE,
    CAP,
    CAP_TOP,
    CELL_W,
    DESC_D,
    INV_PHI,
    OVERSHOOT,
    PHI,
    SLANT_BRUSH_DEG,
    SLANT_POINTED_DEG,
    W_CLASSIC,
    Y_DESC_D,
    Y_LOWER_PHI,
    Y_MID,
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
    oval_terminal,
    smooth_swell,
    variable_stroke,
)


def build_capitals_broad_nib() -> dict:
    nib_w = CAP / (PHI ** 4) * 0.86
    nib_h = nib_w / (PHI ** 3)
    ang = ANGLE_BROAD_DEG

    def S(segs: List[Cubic], scale_w: float = 1.0, scale_fn=None) -> str:
        return broad_nib_stroke(segs, nib_w * scale_w, nib_h * scale_w, angle_deg=ang, scale_fn=scale_fn)

    glyphs = {}
    cx = CELL_W / 2.0

    # А
    hw = W_CLASSIC * 0.495
    apex = (cx - 1.0, CAP_TOP + 4.0)
    foot_l = (cx - hw + 18, BASELINE - 4)
    foot_r = (cx + hw - 14, BASELINE - 4)
    cross_y = Y_LOWER_PHI
    t_cross = (cross_y - apex[1]) / (foot_l[1] - apex[1])
    x_cl = apex[0] + t_cross * (foot_l[0] - apex[0]) + 8
    x_cr = apex[0] + t_cross * (foot_r[0] - apex[0]) - 6

    glyphs["А"] = {
        "advance": 462,
        "box_w": W_CLASSIC,
        "paths": [
            S([(apex, (cx - hw * 0.35, CAP_TOP + CAP * 0.37), (cx - hw * 0.67, BASELINE - CAP * 0.24), foot_l)], scale_w=0.95),
            S([((apex[0] + 5, apex[1] + 2), (cx + hw * 0.33, CAP_TOP + CAP * 0.35), (cx + hw * 0.63, BASELINE - CAP * 0.25), foot_r)], scale_w=1.0),
            S([((apex[0] - 28, apex[1] + 18), (apex[0] - 14, apex[1] + 2), (apex[0] - 2, apex[1] - 1), (apex[0] + 8, apex[1] + 3))],
              scale_w=0.58, scale_fn=lambda u: 0.45 + 0.55 * math.sin(u * math.pi * 0.85)),
            S([((x_cl - 6, cross_y + 2), (cx - 12, cross_y - 2), (cx + 16, cross_y - 1), (x_cr + 4, cross_y + 1))], scale_w=0.72),
            S([line_to_cubic((foot_l[0] - 28, BASELINE - 1), (foot_l[0] + 30, BASELINE - 1))], scale_w=0.54),
            S([line_to_cubic((foot_r[0] - 28, BASELINE - 1), (foot_r[0] + 32, BASELINE - 1))], scale_w=0.58),
        ],
    }

    # О
    rx = W_CLASSIC * 0.478
    ry = CAP / 2.0 + OVERSHOOT - nib_h * 0.72
    glyphs["О"] = {
        "advance": 468,
        "box_w": W_CLASSIC,
        "paths": [
            broad_nib_oval(cx, Y_MID, rx, ry, nib_w * 0.99, nib_h * 0.95, angle_deg=ang, stress_deg=-3.0),
        ],
    }

    # Д
    base_half = W_CLASSIC * 0.515
    top_half = base_half * INV_PHI
    y_roof = CAP_TOP + 10
    y_bar = BASELINE - nib_h * 0.45
    r_x = cx + top_half + 12
    l_top = (cx - top_half + 10, y_roof + 6)
    l_bot = (cx - base_half + 42, y_bar - 4)
    bar_l = cx - base_half + 4
    bar_r = cx + base_half - 2

    glyphs["Д"] = {
        "advance": 476,
        "box_w": W_CLASSIC * 1.03,
        "paths": [
            S([line_to_cubic((l_top[0] - 18, y_roof + 2), (r_x + 24, y_roof + 2))], scale_w=0.78),
            S([((l_top[0] + 4, y_roof + 4),
                (l_top[0] - 6, CAP_TOP + CAP * 0.42),
                (l_bot[0] + 10, BASELINE - CAP * 0.24),
                (l_bot[0] - 18, y_bar - 2))], scale_w=0.92),
            S([((r_x, y_roof + 4), (r_x, CAP_TOP + CAP * 0.36), (r_x, BASELINE - CAP * 0.32), (r_x, y_bar))], scale_w=1.0),
            S([line_to_cubic((bar_l, y_bar), (bar_r, y_bar))], scale_w=0.82),
            S([((bar_l + 14, y_bar - 2), (bar_l + 10, y_bar + DESC_D * 0.48), (bar_l + 2, y_bar + DESC_D * 0.85), (bar_l - 8, Y_DESC_D - 6))],
              scale_w=0.86, scale_fn=lambda u: 1.0 - 0.36 * (u ** 1.3)),
            S([((bar_r - 12, y_bar - 2), (bar_r - 12, y_bar + DESC_D * 0.50), (bar_r - 16, y_bar + DESC_D * 0.86), (bar_r - 22, Y_DESC_D - 6))],
              scale_w=0.90, scale_fn=lambda u: 1.0 - 0.36 * (u ** 1.3)),
        ],
    }

    # Я
    stem_x = cx + W_CLASSIC * 0.32
    bowl_l = cx - W_CLASSIC * 0.39
    bowl_top = CAP_TOP + 11
    bowl_bot = Y_LOWER_PHI
    bowl_mid_y = (bowl_top + bowl_bot) / 2.0
    leg_end = (cx - W_CLASSIC * 0.38, BASELINE - 6)

    glyphs["Я"] = {
        "advance": 456,
        "box_w": W_CLASSIC * 0.90,
        "paths": [
            S([((stem_x, CAP_TOP + 10), (stem_x, CAP_TOP + CAP * 0.35), (stem_x, BASELINE - CAP * 0.32), (stem_x, BASELINE - 4))], scale_w=1.0),
            S([line_to_cubic((stem_x - 24, CAP_TOP + 6), (stem_x + 26, CAP_TOP + 6))], scale_w=0.52),
            S([line_to_cubic((stem_x - 26, BASELINE - 1), (stem_x + 30, BASELINE - 1))], scale_w=0.58),
            S([
                ((stem_x - 4, bowl_top), (stem_x - 92, bowl_top - 4), (bowl_l, bowl_top + 40), (bowl_l, bowl_mid_y)),
                ((bowl_l, bowl_mid_y), (bowl_l, bowl_bot - 36), (stem_x - 92, bowl_bot + 4), (stem_x - 4, bowl_bot)),
            ], scale_w=0.92),
            S([((bowl_l + 138, bowl_bot - 1), (cx - 8, bowl_bot + 52), (cx - W_CLASSIC * 0.22, BASELINE - 46), leg_end)], scale_w=0.92),
            S([((leg_end[0] - 26, BASELINE - 3), (leg_end[0] - 10, BASELINE + 2), (leg_end[0] + 8, BASELINE + 1), (leg_end[0] + 22, BASELINE - 8))],
              scale_w=0.54, scale_fn=lambda u: 0.45 + 0.55 * math.sin(u * math.pi)),
        ],
    }

    return {
        "id": "broad-nib",
        "num": "01",
        "title": "Ширококонечное перо",
        "title_en": "Humanist Broad-Nib",
        "subtitle": "Гуманистический каллиграфический",
        "tagline": "Классика ренессансного манускрипта: чёткий угол пера atan(1/φ) = 31.7°, мягкий контраст φ³ (4.24×), монументальный ритм.",
        "angle_deg": ang,
        "slant_deg": 0.0,
        "contrast": f"φ³ ≈ {PHI**3:.2f}:1",
        "angle_label": f"перо atan(1/φ) = {ang:.1f}°",
        "glyphs": glyphs,
    }


def build_capitals_pointed_pen() -> dict:
    t_thin = 7.6
    t_thick = t_thin * (PHI ** 4)
    slant = SLANT_POINTED_DEG

    def V(segs: List[Cubic], w_fn: Callable[[float], float]) -> str:
        return variable_stroke(slant_segments(segs, slant), w_fn, cap_start="round", cap_end="round")

    def P(pt: Point) -> Point:
        return slant_point(pt, slant)

    glyphs = {}
    cx = CELL_W / 2.0 - 8

    # А
    hw = W_CLASSIC * 0.455
    apex = (cx + 2, CAP_TOP + 2)
    foot_l = (cx - hw + 6, BASELINE)
    foot_r = (cx + hw - 6, BASELINE)
    cross_y = Y_LOWER_PHI
    t_c = (cross_y - apex[1]) / (foot_l[1] - apex[1])
    x_cl = apex[0] + t_c * (foot_l[0] - apex[0])
    x_cr = apex[0] + t_c * (foot_r[0] - apex[0])

    glyphs["А"] = {
        "advance": 468,
        "box_w": W_CLASSIC,
        "paths": [
            V([
                ((foot_l[0] - 64, BASELINE - 50), (foot_l[0] - 78, BASELINE - 4), (foot_l[0] - 34, BASELINE + 28), (foot_l[0] + 4, BASELINE - 8)),
                ((foot_l[0] + 4, BASELINE - 8), (cx - hw * 0.54, BASELINE - CAP * 0.34), (cx - hw * 0.28, CAP_TOP + CAP * 0.30), apex),
            ], lambda u: t_thin),
            V([(apex, (cx + hw * 0.26, CAP_TOP + CAP * 0.30), (cx + hw * 0.62, BASELINE - CAP * 0.32), (foot_r[0] - 4, BASELINE - 6))],
              smooth_swell(t_thin, t_thick, peak=0.52, power_in=0.92, power_out=1.25)),
            V([((foot_r[0] - 4, BASELINE - 6), (foot_r[0] + 10, BASELINE + 14), (foot_r[0] + 38, BASELINE + 4), (foot_r[0] + 54, BASELINE - 28))],
              lambda u: t_thin * (1.0 - 0.18 * u)),
            V([((x_cl - 22, cross_y + 8), (cx - 12, cross_y - 7), (cx + 26, cross_y + 4), (x_cr + 12, cross_y - 3))],
              smooth_swell(t_thin * 0.85, t_thin * 1.65, peak=0.50, power_in=1.2, power_out=1.2)),
            oval_terminal(*P((foot_l[0] - 60, BASELINE - 50)), t_thin * 1.35, -18.0),
        ],
    }

    # О
    rx = W_CLASSIC * 0.448
    ry = CAP / 2.0 + OVERSHOOT - 4.0
    left_arc = [
        ((cx + 2, CAP_TOP - OVERSHOOT + 4), (cx - rx * 0.88, CAP_TOP - OVERSHOOT + 4), (cx - rx, Y_MID - ry * 0.56), (cx - rx, Y_MID)),
        ((cx - rx, Y_MID), (cx - rx, Y_MID + ry * 0.56), (cx - rx * 0.86, BASELINE + OVERSHOOT - 4), (cx + 2, BASELINE + OVERSHOOT - 4)),
    ]
    right_arc = [
        ((cx + 2, CAP_TOP - OVERSHOOT + 4), (cx + rx * 0.86, CAP_TOP - OVERSHOOT + 4), (cx + rx, Y_MID - ry * 0.56), (cx + rx, Y_MID)),
        ((cx + rx, Y_MID), (cx + rx, Y_MID + ry * 0.56), (cx + rx * 0.86, BASELINE + OVERSHOOT - 4), (cx + 2, BASELINE + OVERSHOOT - 4)),
    ]
    inner_swash = [
        ((cx - 8, CAP_TOP + 8), (cx + 28, CAP_TOP + 18), (cx + 66, CAP_TOP + 58), (cx + 48, CAP_TOP + 114)),
        ((cx + 48, CAP_TOP + 114), (cx + 32, CAP_TOP + 158), (cx - 14, CAP_TOP + 156), (cx - 24, CAP_TOP + 124)),
        ((cx - 24, CAP_TOP + 124), (cx - 28, CAP_TOP + 106), (cx - 14, CAP_TOP + 96), (cx - 2, CAP_TOP + 104)),
    ]
    glyphs["О"] = {
        "advance": 468,
        "box_w": W_CLASSIC,
        "paths": [
            V(left_arc, smooth_swell(t_thin, t_thick, peak=0.50, power_in=0.95, power_out=0.95)),
            V(right_arc, smooth_swell(t_thin, t_thin * (PHI ** 1.6), peak=0.50, power_in=1.1, power_out=1.1)),
            V(inner_swash, smooth_swell(t_thin * 0.82, t_thin * 1.48, peak=0.35, power_in=1.1, power_out=1.2)),
            oval_terminal(*P((cx - 2, CAP_TOP + 104)), t_thin * 1.12, 12.0),
        ],
    }

    # Д
    bh = W_CLASSIC * 0.505
    th_top = bh * INV_PHI
    r_x = cx + th_top + 10
    l_top = (cx - th_top + 12, CAP_TOP + 10)
    l_bot = (cx - bh + 48, BASELINE)
    bar_l = cx - bh
    bar_r = cx + bh + 4

    glyphs["Д"] = {
        "advance": 496,
        "box_w": W_CLASSIC * 1.04,
        "paths": [
            V([((l_top[0] - 54, CAP_TOP + 34), (l_top[0] - 12, CAP_TOP - 10), (cx + 28, CAP_TOP + 24), (r_x + 36, CAP_TOP + 4))],
              smooth_swell(t_thin * 0.85, t_thin * 2.1, peak=0.52, power_in=1.15, power_out=1.15)),
            V([((l_top[0] + 6, CAP_TOP + 12), (l_top[0] - 10, CAP_TOP + CAP * 0.42), (l_bot[0] + 22, BASELINE - CAP * 0.24), (l_bot[0] - 18, BASELINE - 2))],
              smooth_swell(t_thin * 0.9, t_thin * 1.9, peak=0.44, power_in=1.1, power_out=1.1)),
            V([((r_x, CAP_TOP + 8), (r_x - 2, CAP_TOP + CAP * 0.42), (r_x - 1, BASELINE - CAP * 0.28), (r_x - 2, BASELINE - 1))],
              smooth_swell(t_thin, t_thick, peak=0.48, power_in=0.72, power_out=0.88)),
            V([((bar_l - 8, BASELINE - 2), (cx - 48, BASELINE + 10), (cx + 48, BASELINE - 10), (bar_r + 8, BASELINE - 2))],
              smooth_swell(t_thin * 0.9, t_thin * 2.0, peak=0.50, power_in=1.1, power_out=1.1)),
            V([
                ((bar_l + 6, BASELINE - 2), (bar_l - 2, BASELINE + DESC_D * 0.66), (bar_l - 22, Y_DESC_D + 18), (bar_l - 48, Y_DESC_D - 8)),
                ((bar_l - 48, Y_DESC_D - 8), (bar_l - 62, Y_DESC_D - 32), (bar_l - 38, Y_DESC_D - 54), (bar_l - 18, Y_DESC_D - 40)),
            ], smooth_swell(t_thin * 0.88, t_thin * 1.85, peak=0.22, power_in=0.95, power_out=1.15)),
            V([
                ((bar_r - 2, BASELINE - 2), (bar_r - 6, BASELINE + DESC_D * 0.66), (bar_r - 26, Y_DESC_D + 18), (bar_r - 52, Y_DESC_D - 8)),
                ((bar_r - 52, Y_DESC_D - 8), (bar_r - 66, Y_DESC_D - 32), (bar_r - 42, Y_DESC_D - 54), (bar_r - 22, Y_DESC_D - 40)),
            ], smooth_swell(t_thin * 0.88, t_thin * 1.85, peak=0.22, power_in=0.95, power_out=1.15)),
            oval_terminal(*P((l_top[0] - 54, CAP_TOP + 34)), t_thin * 1.25, 18.0),
            oval_terminal(*P((bar_l - 18, Y_DESC_D - 40)), t_thin * 1.15, 0.0),
            oval_terminal(*P((bar_r - 22, Y_DESC_D - 40)), t_thin * 1.15, 0.0),
        ],
    }

    # Я
    stem_x = cx + W_CLASSIC * 0.30
    bowl_l = cx - W_CLASSIC * 0.37
    bowl_top = CAP_TOP + 8
    bowl_bot = Y_LOWER_PHI
    bowl_mid_y = (bowl_top + bowl_bot) / 2.0

    glyphs["Я"] = {
        "advance": 466,
        "box_w": W_CLASSIC * 0.90,
        "paths": [
            V([
                ((stem_x - 16, CAP_TOP + 12), (stem_x - 2, CAP_TOP - 2), (stem_x + 2, CAP_TOP + 22), (stem_x, CAP_TOP + 68)),
                ((stem_x, CAP_TOP + 68), (stem_x - 2, CAP_TOP + CAP * 0.44), (stem_x, BASELINE - CAP * 0.28), (stem_x, BASELINE - 4)),
            ], smooth_swell(t_thin, t_thick, peak=0.52, power_in=0.80, power_out=0.92)),
            V([((stem_x, BASELINE - 4), (stem_x + 12, BASELINE + 14), (stem_x + 36, BASELINE + 4), (stem_x + 50, BASELINE - 28))],
              lambda u: t_thin * (1.0 - 0.15 * u)),
            V([
                ((stem_x - 2, bowl_top + 4), (stem_x - 98, bowl_top - 10), (bowl_l, bowl_top + 42), (bowl_l, bowl_mid_y)),
                ((bowl_l, bowl_mid_y), (bowl_l, bowl_bot - 36), (stem_x - 98, bowl_bot + 10), (stem_x - 2, bowl_bot)),
            ], smooth_swell(t_thin, t_thick * 0.68, peak=0.50, power_in=1.05, power_out=1.05)),
            V([
                ((bowl_l + 114, bowl_bot + 2), (cx - 24, bowl_bot + 60), (cx - W_CLASSIC * 0.22, BASELINE + 20), (cx - W_CLASSIC * 0.48, BASELINE - 14)),
                ((cx - W_CLASSIC * 0.48, BASELINE - 14), (cx - W_CLASSIC * 0.62, BASELINE - 44), (cx - W_CLASSIC * 0.48, BASELINE - 78), (cx - W_CLASSIC * 0.24, BASELINE - 64)),
            ], smooth_swell(t_thin, t_thick * 0.54, peak=0.32, power_in=0.92, power_out=1.22)),
            oval_terminal(*P((cx - W_CLASSIC * 0.24, BASELINE - 64)), t_thin * 1.25, -10.0),
        ],
    }

    return {
        "id": "pointed-pen",
        "num": "02",
        "title": "Остроконечное перо",
        "title_en": "Pointed Pen Copperplate",
        "subtitle": "Копперплейт со спиралями φ",
        "tagline": "Праздничная элегантность нажима: высокий контраст φ⁴ (6.85×), наклон atan(1/φ³) = 13.3°, воздушные завитки по золотой спирали.",
        "angle_deg": 0.0,
        "slant_deg": slant,
        "contrast": f"φ⁴ ≈ {PHI**4:.2f}:1",
        "angle_label": f"наклон atan(1/φ³) = {slant:.1f}°",
        "glyphs": glyphs,
    }


def build_capitals_brush() -> dict:
    t_thin = 24.0
    t_thick = t_thin * (PHI ** 2)
    slant = SLANT_BRUSH_DEG

    def B(segs: List[Cubic], w_fn: Callable[[float], float], cap_s="point", cap_e="point", ext_s=10.0, ext_e=18.0) -> str:
        return variable_stroke(
            slant_segments(segs, slant), w_fn,
            cap_start=cap_s, cap_end=cap_e,
            sharp_start_len=ext_s, sharp_end_len=ext_e,
        )

    glyphs = {}
    cx = CELL_W / 2.0 - 4

    # А
    hw = W_CLASSIC * 0.48
    apex = (cx + 2, CAP_TOP + 2)
    foot_l = (cx - hw + 4, BASELINE - 4)
    foot_r = (cx + hw - 2, BASELINE - 2)
    cross_y = Y_LOWER_PHI

    glyphs["А"] = {
        "advance": 468,
        "box_w": W_CLASSIC,
        "paths": [
            B([((apex[0] - 4, apex[1] + 4), (cx - hw * 0.46, CAP_TOP + CAP * 0.36), (cx - hw * 0.78, BASELINE - CAP * 0.24), (foot_l[0] - 12, foot_l[1] + 4))],
              brush_taper(20.0, t_thick * 0.64, 5.5, peak_at=0.22, sustain=0.38, ease_out=1.35), cap_s="round", cap_e="point", ext_e=16.0),
            B([((apex[0] - 6, apex[1] - 2), (cx + hw * 0.34, CAP_TOP + CAP * 0.34), (cx + hw * 0.62, BASELINE - CAP * 0.20), (foot_r[0] + 18, foot_r[1] + 4))],
              brush_taper(22.0, t_thick * 1.04, 7.0, peak_at=0.22, sustain=0.40, ease_out=1.4), cap_s="round", cap_e="point", ext_e=20.0),
            B([((cx - hw * 0.78, cross_y + 12), (cx - 10, cross_y - 16), (cx + 46, cross_y - 8), (cx + hw * 0.88, cross_y + 2))],
              brush_taper(8.5, t_thick * 0.44, 4.5, peak_at=0.30, sustain=0.26, ease_out=1.45), cap_s="point", cap_e="point", ext_s=14.0, ext_e=24.0),
        ],
    }

    # О
    rx = W_CLASSIC * 0.455
    ry = CAP / 2.0 + OVERSHOOT - 20
    kinetic_o = [
        ((cx + 38, CAP_TOP + 24), (cx - rx * 0.56, CAP_TOP - 10), (cx - rx, Y_MID - ry * 0.56), (cx - rx, Y_MID + 8)),
        ((cx - rx, Y_MID + 8), (cx - rx, BASELINE - 44), (cx - rx * 0.58, BASELINE + 14), (cx + 12, BASELINE + 4)),
        ((cx + 12, BASELINE + 4), (cx + rx * 0.80, BASELINE - 4), (cx + rx, Y_MID + ry * 0.48), (cx + rx, Y_MID - 12)),
        ((cx + rx, Y_MID - 12), (cx + rx, CAP_TOP + 46), (cx + rx * 0.56, CAP_TOP - 10), (cx - 12, CAP_TOP + 12)),
    ]

    def o_pressure(u: float) -> float:
        if u < 0.08:
            return 14.0 + (t_thick * 0.96 - 14.0) * math.sin(u / 0.08 * math.pi / 2.0)
        if u < 0.48:
            return t_thick * (0.96 - 0.14 * math.sin((u - 0.08) / 0.40 * math.pi * 0.5))
        if u < 0.72:
            s = (u - 0.48) / 0.24
            return t_thick * 0.82 + (t_thin * 1.15 - t_thick * 0.82) * (0.5 - 0.5 * math.cos(s * math.pi))
        if u < 0.90:
            s = (u - 0.72) / 0.18
            return t_thin * 1.15 + (t_thin * 1.65 - t_thin * 1.15) * math.sin(s * math.pi * 0.8)
        return 6.0 + (t_thin * 1.38 - 6.0) * max(0.0, (1.0 - u) / 0.10) ** 1.3

    glyphs["О"] = {
        "advance": 468,
        "box_w": W_CLASSIC,
        "paths": [B(kinetic_o, o_pressure, cap_s="point", cap_e="point", ext_s=14.0, ext_e=22.0)],
    }

    # Д
    bh = W_CLASSIC * 0.50
    th_top = bh * INV_PHI
    r_x = cx + th_top + 12
    l_top = (cx - th_top + 10, CAP_TOP + 12)
    l_bot = (cx - bh + 44, BASELINE - 12)
    bar_l = cx - bh - 4
    bar_r = cx + bh + 6

    glyphs["Д"] = {
        "advance": 486,
        "box_w": W_CLASSIC * 1.04,
        "paths": [
            B([((l_top[0] - 28, CAP_TOP + 16), (cx - 10, CAP_TOP - 8), (cx + 50, CAP_TOP + 4), (r_x + 36, CAP_TOP + 14))],
              brush_taper(10.0, t_thick * 0.58, 6.0, peak_at=0.28, sustain=0.30, ease_out=1.4), cap_s="point", cap_e="point", ext_s=12.0, ext_e=22.0),
            B([((l_top[0] + 6, CAP_TOP + 14), (l_top[0] - 8, CAP_TOP + CAP * 0.42), (l_bot[0] + 10, BASELINE - CAP * 0.25), (l_bot[0] - 18, BASELINE - 10))],
              brush_taper(20.0, t_thick * 0.68, 12.0, peak_at=0.24, sustain=0.40, ease_out=1.2), cap_s="round", cap_e="point", ext_e=12.0),
            B([((r_x + 2, CAP_TOP + 14), (r_x - 4, CAP_TOP + CAP * 0.42), (r_x - 6, BASELINE - CAP * 0.25), (r_x - 2, BASELINE - 10))],
              brush_taper(26.0, t_thick * 1.02, 18.0, peak_at=0.24, sustain=0.44, ease_out=1.15), cap_s="round", cap_e="round"),
            B([((bar_l - 8, BASELINE - 2), (cx - 46, BASELINE - 14), (cx + 50, BASELINE - 12), (bar_r + 18, BASELINE - 6))],
              brush_taper(11.0, t_thick * 0.60, 5.5, peak_at=0.26, sustain=0.36, ease_out=1.45), cap_s="point", cap_e="point", ext_s=12.0, ext_e=22.0),
            B([((bar_l + 6, BASELINE - 9), (bar_l - 2, BASELINE + DESC_D * 0.42), (bar_l - 14, BASELINE + DESC_D * 0.80), (bar_l - 34, Y_DESC_D + 2))],
              brush_taper(30.0, t_thick * 0.56, 3.5, peak_at=0.14, sustain=0.20, ease_out=1.55), cap_s="round", cap_e="point", ext_e=18.0),
            B([((bar_r - 2, BASELINE - 10), (bar_r - 10, BASELINE + DESC_D * 0.40), (bar_r - 22, BASELINE + DESC_D * 0.78), (bar_r - 40, Y_DESC_D + 2))],
              brush_taper(32.0, t_thick * 0.58, 3.5, peak_at=0.14, sustain=0.20, ease_out=1.55), cap_s="round", cap_e="point", ext_e=18.0),
        ],
    }

    # Я
    stem_x = cx + W_CLASSIC * 0.30
    bowl_l = cx - W_CLASSIC * 0.39
    bowl_top = CAP_TOP + 10
    bowl_bot = Y_LOWER_PHI
    bowl_mid_y = (bowl_top + bowl_bot) / 2.0

    glyphs["Я"] = {
        "advance": 468,
        "box_w": W_CLASSIC * 0.90,
        "paths": [
            B([((stem_x - 2, CAP_TOP + 6), (stem_x + 2, CAP_TOP + CAP * 0.38), (stem_x - 2, BASELINE - CAP * 0.28), (stem_x + 6, BASELINE - 2))],
              brush_taper(24.0, t_thick * 1.0, 9.0, peak_at=0.22, sustain=0.42, ease_out=1.35), cap_s="round", cap_e="point", ext_e=16.0),
            B([
                ((stem_x + 2, bowl_top + 4), (stem_x - 94, bowl_top - 12), (bowl_l, bowl_top + 38), (bowl_l, bowl_mid_y)),
                ((bowl_l, bowl_mid_y), (bowl_l, bowl_bot - 30), (stem_x - 92, bowl_bot + 10), (stem_x + 2, bowl_bot - 2)),
            ], smooth_swell(t_thin * 0.95, t_thick * 0.92, peak=0.48, power_in=0.92, power_out=1.08), cap_s="round", cap_e="round"),
            B([((bowl_l + 118, bowl_bot - 4), (cx - 18, bowl_bot + 52), (cx - W_CLASSIC * 0.22, BASELINE - 24), (cx - W_CLASSIC * 0.50, BASELINE - 4))],
              brush_taper(36.0, t_thick * 0.84, 4.0, peak_at=0.20, sustain=0.24, ease_out=1.55), cap_s="round", cap_e="point", ext_e=22.0),
        ],
    }

    return {
        "id": "brush",
        "num": "03",
        "title": "Широкая кисть",
        "title_en": "Expressive Neo-Brush",
        "subtitle": "Нео-каллиграфия / Акцидентный",
        "tagline": "Живая современная энергия: тёплый контраст тела φ² (2.62×), лёгкий наклон atan(1/φ⁴) = 8.3°, острые сходы кисти на отрыве.",
        "angle_deg": 0.0,
        "slant_deg": slant,
        "contrast": f"φ² ≈ {PHI**2:.2f}:1",
        "angle_label": f"наклон atan(1/φ⁴) = {slant:.1f}°",
        "glyphs": glyphs,
    }


def build_all_capitals() -> List[dict]:
    return [
        build_capitals_broad_nib(),
        build_capitals_pointed_pen(),
        build_capitals_brush(),
    ]
