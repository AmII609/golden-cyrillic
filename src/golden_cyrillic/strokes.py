"""
Analytical Calligraphic Stroke Envelope Engines.

1. Broad-Nib Envelope (Minkowski Sum with Rotated Elliptical Nib):
   For a flat elliptical nib with semi-axes (a, b) rotated by angle α, the
   exact outer contact offset in curve-normal direction N̂ is:

       o(N̂) = (M · N̂) / sqrt(N̂ᵀ · M · N̂),   M = R(α) · diag(a², b²) · R(α)ᵀ

   This produces authentic flat-pen modulation where stroke thickness varies
   analytically with direction — without overlapping circles or jagged seams.

2. Pressure-Modulated Envelopes (Pointed Pen, Spencerian, Brush, Display):
   Arc-length parameterized variable-width offsets with sculpted swells,
   lifted-brush tapered tips, Optima-like flared waists, and teardrop terminals.
"""

from __future__ import annotations

import math
from typing import Callable, List

import numpy as np

from .math_phi import (
    ANGLE_BROAD_DEG,
    Cubic,
    arc_param,
    line_to_cubic,
    poly_to_svg_d,
    sample_path,
)


def broad_nib_stroke(
    segments: List[Cubic],
    nib_width: float,
    nib_thickness: float,
    angle_deg: float = ANGLE_BROAD_DEG,
    n_per_seg: int = 90,
    scale_fn: Callable[[float], float] | None = None,
    cap_style: str = "chisel",
) -> str:
    """Exact differential-geometry envelope of a rotated elliptical broad-nib."""
    pts, tans = sample_path(segments, n_per_seg=n_per_seg)
    u = arc_param(pts)
    normals = np.column_stack([-tans[:, 1], tans[:, 0]])

    rad = math.radians(angle_deg)
    ca, sa = math.cos(rad), -math.sin(rad)
    rot = np.array([[ca, -sa], [sa, ca]])

    a_base = nib_width / 2.0
    b_base = nib_thickness / 2.0
    scales = (
        np.array([scale_fn(float(t)) for t in u])
        if scale_fn is not None
        else np.ones(len(pts))
    )

    cov = rot @ np.diag([a_base ** 2, b_base ** 2]) @ rot.T
    mn = normals @ cov.T
    denom = np.sqrt(np.maximum(np.sum(normals * mn, axis=1, keepdims=True), 1e-12))
    offsets = (mn / denom) * scales[:, None]

    left = pts + offsets
    right = pts - offsets

    def nib_cap(
        center: np.ndarray,
        scale: float,
        side_from: np.ndarray,
        side_to: np.ndarray,
    ) -> List[np.ndarray]:
        if cap_style == "round":
            ang0 = math.atan2(side_from[1] - center[1], side_from[0] - center[0])
            ang1 = math.atan2(side_to[1] - center[1], side_to[0] - center[0])
            diff = (ang1 - ang0) % (2.0 * math.pi)
            if diff > math.pi:
                diff -= 2.0 * math.pi
            ts = np.linspace(ang0, ang0 + diff, 10)[1:-1]
            r = float(np.linalg.norm(side_from - center))
            return [center + np.array([math.cos(a), math.sin(a)]) * r for a in ts]

        a = a_base * scale
        b = b_base * scale
        v_from = rot.T @ (side_from - center)
        v_to = rot.T @ (side_to - center)
        th0 = math.atan2(v_from[1] / max(b, 1e-6), v_from[0] / max(a, 1e-6))
        th1 = math.atan2(v_to[1] / max(b, 1e-6), v_to[0] / max(a, 1e-6))
        diff = (th1 - th0) % (2.0 * math.pi)
        if diff > math.pi:
            diff -= 2.0 * math.pi
        ths = np.linspace(th0, th0 + diff, 10)[1:-1]
        return [center + rot @ np.array([a * math.cos(th), b * math.sin(th)]) for th in ths]

    if np.linalg.norm(pts[0] - pts[-1]) < 1.5:
        return poly_to_svg_d(left, close=True) + " " + poly_to_svg_d(right[::-1], close=True)

    end_cap = nib_cap(pts[-1], float(scales[-1]), left[-1], right[-1])
    start_cap = nib_cap(pts[0], float(scales[0]), right[0], left[0])
    parts = [left]
    if end_cap:
        parts.append(np.array(end_cap))
    parts.append(right[::-1])
    if start_cap:
        parts.append(np.array(start_cap))
    return poly_to_svg_d(np.vstack(parts), close=True)


def broad_nib_oval(
    cx: float,
    cy: float,
    rx: float,
    ry: float,
    nib_width: float,
    nib_thickness: float,
    angle_deg: float = ANGLE_BROAD_DEG,
    stress_deg: float = 0.0,
    n_pts: int = 240,
) -> str:
    """Closed broad-nib oval emitted as an exact even-odd compound SVG path."""
    th = np.linspace(0.0, 2.0 * math.pi, n_pts, endpoint=False)
    sr = math.radians(-stress_deg)
    cs, ss = math.cos(sr), math.sin(sr)
    lx = rx * np.cos(th)
    ly = ry * np.sin(th)
    pts = np.column_stack([cx + lx * cs - ly * ss, cy + lx * ss + ly * cs])

    dlx = -rx * np.sin(th)
    dly = ry * np.cos(th)
    tx = dlx * cs - dly * ss
    ty = dlx * ss + dly * cs
    tn = np.sqrt(tx ** 2 + ty ** 2)
    normals = np.column_stack([-ty / tn, tx / tn])

    rad = math.radians(angle_deg)
    ca, sa = math.cos(rad), -math.sin(rad)
    rot = np.array([[ca, -sa], [sa, ca]])
    a = nib_width / 2.0
    b = nib_thickness / 2.0
    cov = rot @ np.diag([a ** 2, b ** 2]) @ rot.T
    mn = normals @ cov.T
    denom = np.sqrt(np.maximum(np.sum(normals * mn, axis=1, keepdims=True), 1e-12))
    offsets = mn / denom

    outer = pts + offsets
    inner = pts - offsets
    return poly_to_svg_d(outer, close=True) + " " + poly_to_svg_d(inner[::-1], close=True)


def variable_stroke(
    segments: List[Cubic],
    width_fn: Callable[[float], float],
    n_per_seg: int = 96,
    cap_start: str = "round",
    cap_end: str = "round",
    sharp_start_len: float = 0.0,
    sharp_end_len: float = 0.0,
) -> str:
    """Arc-length parameterized variable-width calligraphic stroke."""
    pts, tans = sample_path(segments, n_per_seg=n_per_seg)
    u = arc_param(pts)
    widths = np.array([max(0.8, width_fn(float(t))) for t in u])
    half_w = widths / 2.0
    normals = np.column_stack([-tans[:, 1], tans[:, 0]])

    left = pts + normals * half_w[:, None]
    right = pts - normals * half_w[:, None]

    def build_cap(
        center: np.ndarray,
        tan_vec: np.ndarray,
        radius: float,
        outward: float,
        style: str,
        ext: float,
    ) -> List[np.ndarray]:
        if style == "flat" or radius < 0.7:
            return []
        d = tan_vec * outward
        n_vec = np.array([-d[1], d[0]])
        if style == "point":
            return [center + d * max(ext, radius * 1.6)]
        angs = np.linspace(-math.pi / 2.0, math.pi / 2.0, 10)[1:-1]
        return [center + radius * (math.sin(a) * n_vec + math.cos(a) * d) for a in angs]

    parts = [left]
    ec = build_cap(pts[-1], tans[-1], float(half_w[-1]), +1.0, cap_end, sharp_end_len)
    if ec:
        parts.append(np.array(ec))
    parts.append(right[::-1])
    sc = build_cap(pts[0], tans[0], float(half_w[0]), -1.0, cap_start, sharp_start_len)
    if sc:
        parts.append(np.array(sc))
    return poly_to_svg_d(np.vstack(parts), close=True)


def oval_terminal(cx: float, cy: float, r: float, angle_deg: float = -22.0) -> str:
    """Delicate engraved teardrop / ball terminal."""
    th = np.linspace(0.0, 2.0 * math.pi, 44, endpoint=False)
    rad = math.radians(angle_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    lx = r * 1.12 * np.cos(th)
    ly = r * 0.90 * np.sin(th)
    pts = np.column_stack([cx + lx * ca - ly * sa, cy + lx * sa + ly * ca])
    return poly_to_svg_d(pts, close=True)


def flared_stem(x: float, y0: float, y1: float, w: float, flare: float = 0.14) -> str:
    """Subtle Optima-inspired flared vertical stem (narrowed waist, firm terminals)."""
    return variable_stroke(
        [line_to_cubic((x, y0), (x, y1))],
        lambda u: w * (1.0 - flare * math.sin(u * math.pi)),
        cap_start="flat",
        cap_end="flat",
    )


def razor_serif(cx: float, y: float, half_len: float, thin: float) -> str:
    """Hairline horizontal display serif gently swelling at its root."""
    return variable_stroke(
        [line_to_cubic((cx - half_len, y), (cx + half_len, y))],
        lambda u: thin * (0.72 + 0.55 * math.sin(u * math.pi)),
        cap_start="round",
        cap_end="round",
    )


def smooth_swell(
    t_min: float,
    t_max: float,
    peak: float = 0.50,
    power_in: float = 1.0,
    power_out: float = 1.0,
    start_val: float | None = None,
    end_val: float | None = None,
) -> Callable[[float], float]:
    """Continuous pointed-pen pressure curve peaking at `peak`."""
    sv = t_min if start_val is None else start_val
    ev = t_min if end_val is None else end_val

    def fn(u: float) -> float:
        if u <= peak:
            s = max(0.0, min(1.0, u / max(peak, 1e-6)))
            return sv + (t_max - sv) * (math.sin(s * math.pi / 2.0) ** power_in)
        s = max(0.0, min(1.0, (1.0 - u) / max(1.0 - peak, 1e-6)))
        return ev + (t_max - ev) * (math.sin(s * math.pi / 2.0) ** power_out)

    return fn


def brush_taper(
    t_start: float,
    t_peak: float,
    t_end: float,
    peak_at: float = 0.30,
    sustain: float = 0.28,
    ease_out: float = 1.35,
) -> Callable[[float], float]:
    """Lifted-brush pressure envelope: rapid bloom -> sustained body -> crisp bristle taper."""
    p1 = max(0.04, peak_at)
    p2 = min(0.96, peak_at + sustain)

    def fn(u: float) -> float:
        if u <= p1:
            s = u / p1
            return t_start + (t_peak - t_start) * (math.sin(s * math.pi / 2.0) ** 0.8)
        if u <= p2:
            s = (u - p1) / max(p2 - p1, 1e-6)
            return t_peak * (1.0 - 0.08 * s)
        s = (1.0 - u) / max(1.0 - p2, 1e-6)
        return t_end + (t_peak * 0.92 - t_end) * (max(0.0, s) ** ease_out)

    return fn
