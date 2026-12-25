"""
Golden Ratio (φ) Mathematical System & Bézier Primitives.

Every metric, nib angle, italic slant, contrast ratio, and optical overshoot
in this project derives strictly from the Golden Ratio:

    φ = (1 + √5) / 2 ≈ 1.618033988749895

Key structural identities used across the type system:
  - Vertical capital bands:  φ⁻² + φ⁻³ + φ⁻² = 0.382 + 0.236 + 0.382 = 1.000
  - Lowercase progression:   x-height (φ⁻¹) : ascender room (φ⁻²) : descender (φ⁻³)
  - Chancery progression:    x-height (φ⁻¹·⁵) / descender (φ⁻²·⁵) = φ
  - Optical overshoot:       1 / φ⁸ ≈ 2.129%  (canonical typographic overshoot)
  - Lowercase stem weight:   φ⁻⁰·²⁵ ≈ 0.886   (optical weight compensation)
  - Broad-nib angles:        atan(1/φ) = 31.72°  (golden rectangle diagonal)
                             atan(1/√φ) = 38.17° (Kepler triangle angle)
  - Italic slants:           atan(1/φ²) = 20.91°, atan(1/φ³) = 13.28°, atan(1/φ⁴) = 8.30°
"""

from __future__ import annotations

import math
from typing import List, Tuple

import numpy as np

# ---------------------------------------------------------------------------
# Fundamental Golden Ratio Constants
# ---------------------------------------------------------------------------
PHI: float = (1.0 + math.sqrt(5.0)) / 2.0        # 1.6180339887...
INV_PHI: float = 1.0 / PHI                        # 0.6180339887...
INV_PHI2: float = INV_PHI ** 2                    # 0.3819660113...
INV_PHI3: float = INV_PHI ** 3                    # 0.2360679775...
INV_PHI4: float = INV_PHI ** 4                    # 0.1458980338...
INV_PHI5: float = INV_PHI ** 5                    # 0.0901699437...
SQRT_PHI: float = math.sqrt(PHI)                  # 1.2720196495...
INV_SQRT_PHI: float = 1.0 / SQRT_PHI              # 0.7861513778...
LOWER_SCALE: float = PHI ** (-0.25)               # 0.8866517796...

# ---------------------------------------------------------------------------
# Capital Specimen Grid Metrics (SVG y-down coordinates)
# ---------------------------------------------------------------------------
CELL_W: float = 540.0
CELL_H: float = 720.0
WORD_H: float = 780.0

CAP: float = 460.0                                # Capital height (1.000)
BASELINE: float = 568.0                           # Baseline y coordinate
CAP_TOP: float = BASELINE - CAP                   # 108.0

# Capital Golden Horizontal Divisions: INV_PHI2 + INV_PHI3 + INV_PHI2 = 1.0
Y_UPPER_PHI: float = CAP_TOP + CAP * INV_PHI2     # 283.7  (CAP / φ above baseline)
Y_LOWER_PHI: float = BASELINE - CAP * INV_PHI2    # 392.3  (CAP / φ² above baseline)
Y_MID: float = (CAP_TOP + BASELINE) / 2.0         # 338.0
DESC_D: float = CAP * INV_PHI4                    # 67.1   (Д hanging legs below baseline)
Y_DESC_D: float = BASELINE + DESC_D               # 635.1
OVERSHOOT: float = CAP / (PHI ** 8)               # 9.79   (2.13% of CAP)

# Kepler Harmonic Glyph Box Width
W_CLASSIC: float = CAP * INV_SQRT_PHI             # 361.6

# ---------------------------------------------------------------------------
# Lowercase Golden Progressions
# ---------------------------------------------------------------------------
# Standard (01–03): x-height = CAP / φ, descender = CAP / φ³
X_HEIGHT: float = CAP * INV_PHI                   # 284.3
Y_X: float = BASELINE - X_HEIGHT                  # 283.7
Y_X_MID: float = (Y_X + BASELINE) / 2.0           # 425.9
DESC_FULL: float = CAP * INV_PHI3                 # 108.6
Y_DESC_FULL: float = BASELINE + DESC_FULL         # 676.6
DESC_MINI: float = CAP * INV_PHI4 * 0.72          # 48.3 (upright lowercase д)
Y_DESC_MINI: float = BASELINE + DESC_MINI
DOT_Y_STD: float = Y_X - X_HEIGHT * INV_PHI2 * 0.90
OV_X: float = X_HEIGHT / (PHI ** 8)               # 6.05

# Aristocratic Chancery & Spencerian (04–05): x-height = CAP / φ^1.5, desc = CAP / φ^2.5
X_CHANCERY: float = CAP / (PHI ** 1.5)            # 223.5
Y_XC: float = BASELINE - X_CHANCERY               # 344.5
Y_XC_MID: float = (Y_XC + BASELINE) / 2.0         # 456.2
DESC_CHANCERY: float = CAP / (PHI ** 2.5)         # 138.1
Y_DESC_C: float = BASELINE + DESC_CHANCERY        # 706.1
OV_XC: float = X_CHANCERY / (PHI ** 8)            # 4.76

# Swash Editorial Display (06): x-height = CAP / φ^1.25, desc = CAP / φ^2.75
X_DISP: float = CAP / (PHI ** 1.25)               # 252.1
Y_XD: float = BASELINE - X_DISP                   # 315.9
Y_XD_MID: float = (Y_XD + BASELINE) / 2.0         # 442.0
DESC_DISP: float = CAP / (PHI ** 2.75)            # 122.4
Y_DESC_D_LOW: float = BASELINE + DESC_DISP        # 690.4
OV_XD: float = X_DISP / (PHI ** 8)                # 5.37

# ---------------------------------------------------------------------------
# Golden Nib & Italic Slant Angles
# ---------------------------------------------------------------------------
ANGLE_BROAD_DEG: float = math.degrees(math.atan(INV_PHI))        # 31.72°
ANGLE_CHANCERY_DEG: float = math.degrees(math.atan(INV_SQRT_PHI))# 38.17°
SLANT_SPENCER_DEG: float = math.degrees(math.atan(INV_PHI2))     # 20.91°
SLANT_POINTED_DEG: float = math.degrees(math.atan(INV_PHI3))     # 13.28°
SLANT_BRUSH_DEG: float = math.degrees(math.atan(INV_PHI4))       # 8.30°
SLANT_CHANCERY_DEG: float = SLANT_BRUSH_DEG                      # 8.30°

Point = Tuple[float, float]
Cubic = Tuple[Point, Point, Point, Point]


# ---------------------------------------------------------------------------
# Cubic Bézier, Slant, and Golden Spiral Geometry
# ---------------------------------------------------------------------------
def eval_cubic(bez: Cubic, t: np.ndarray) -> np.ndarray:
    """Evaluate a cubic Bézier curve at parameter array t in [0, 1]."""
    p0, p1, p2, p3 = [np.array(p, dtype=float) for p in bez]
    u = 1.0 - t
    return (
        (u ** 3)[:, None] * p0
        + (3.0 * u ** 2 * t)[:, None] * p1
        + (3.0 * u * t ** 2)[:, None] * p2
        + (t ** 3)[:, None] * p3
    )


def eval_cubic_deriv(bez: Cubic, t: np.ndarray) -> np.ndarray:
    """Evaluate the first derivative of a cubic Bézier curve."""
    p0, p1, p2, p3 = [np.array(p, dtype=float) for p in bez]
    u = 1.0 - t
    return (
        (3.0 * u ** 2)[:, None] * (p1 - p0)
        + (6.0 * u * t)[:, None] * (p2 - p1)
        + (3.0 * t ** 2)[:, None] * (p3 - p2)
    )


def sample_path(segments: List[Cubic], n_per_seg: int = 96) -> Tuple[np.ndarray, np.ndarray]:
    """Sample a multi-segment cubic Bézier curve returning (points, unit_tangents)."""
    pts_list = []
    tan_list = []
    for idx, seg in enumerate(segments):
        t = np.linspace(0.0, 1.0, n_per_seg, endpoint=(idx == len(segments) - 1))
        pts = eval_cubic(seg, t)
        ders = eval_cubic_deriv(seg, t)
        norms = np.linalg.norm(ders, axis=1, keepdims=True)
        norms = np.where(norms < 1e-9, 1.0, norms)
        pts_list.append(pts)
        tan_list.append(ders / norms)
    return np.vstack(pts_list), np.vstack(tan_list)


def arc_param(pts: np.ndarray) -> np.ndarray:
    """Return normalized arc-length parameter u in [0, 1]."""
    diffs = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    cum = np.concatenate([[0.0], np.cumsum(diffs)])
    total = cum[-1]
    return cum / total if total > 1e-9 else np.linspace(0.0, 1.0, len(pts))


def line_to_cubic(p0: Point, p3: Point) -> Cubic:
    """Represent a line segment p0 -> p3 as an exact cubic Bézier."""
    x0, y0 = p0
    x3, y3 = p3
    return (
        (x0, y0),
        (x0 + (x3 - x0) / 3.0, y0 + (y3 - y0) / 3.0),
        (x0 + 2.0 * (x3 - x0) / 3.0, y0 + 2.0 * (y3 - y0) / 3.0),
        (x3, y3),
    )


def slant_point(p: Point, deg: float, y_ref: float = BASELINE) -> Point:
    """Apply calligraphic italic shear around y_ref (positive leans top right)."""
    x, y = p
    return (x + (y_ref - y) * math.tan(math.radians(deg)), y)


def slant_segments(segs: List[Cubic], deg: float, y_ref: float = BASELINE) -> List[Cubic]:
    """Shear a list of cubic Bézier segments."""
    if abs(deg) < 1e-6:
        return segs
    return [tuple(slant_point(p, deg, y_ref) for p in seg) for seg in segs]  # type: ignore


def poly_to_svg_d(pts: np.ndarray, close: bool = True) -> str:
    """Serialize an (N, 2) polyline into a compact SVG path `d` attribute."""
    if len(pts) == 0:
        return ""
    parts = [f"M {pts[0, 0]:.1f} {pts[0, 1]:.1f}"]
    parts.extend(f"L {p[0]:.1f} {p[1]:.1f}" for p in pts[1:])
    if close:
        parts.append("Z")
    return " ".join(parts)


def golden_spiral_svg(
    cx: float,
    cy: float,
    r0: float,
    turns: float = 1.65,
    start_deg: float = 0.0,
    n: int = 180,
) -> str:
    """True logarithmic golden spiral r(θ) = r0 · φ^(2θ/π) as an SVG path."""
    b = 2.0 * math.log(PHI) / math.pi
    thetas = np.linspace(0.0, turns * 2.0 * math.pi, n)
    sr = math.radians(start_deg)
    pts = np.column_stack([
        cx + r0 * np.exp(b * thetas) * np.cos(thetas + sr),
        cy + r0 * np.exp(b * thetas) * np.sin(thetas + sr),
    ])
    return poly_to_svg_d(pts, close=False)
