"""
Real OpenType / TrueType / WOFF2 Font Compiler for Phi Chancery.

Pipeline:
  1. Receive analytical Minkowski broad-nib polygon contours (1000 UPM, y-up).
  2. Perform exact 2D Boolean union via `skia-pathops` (`pathops.simplify`) to
     eliminate ALL overlapping stroke intersections and enforce clean winding.
  3. Fit smooth curvature-preserving cubic Bézier splines (preserving crisp
     chiseled corners where turn angle exceeds threshold, smoothing curved arcs
     via Ramer-Douglas-Peucker + Catmull-Rom tangents).
  4. Compile standards-compliant font binaries via `fontTools`:
       - `fonts/PhiChancery-Regular.otf`   (CFF cubic PostScript outlines)
       - `fonts/PhiChancery-Regular.ttf`   (TrueType quadratic outlines via Cu2Qu)
       - `fonts/PhiChancery-Regular.woff2` (Brotli-compressed web font for GitHub Pages)
     with full `head`, `hhea`, `OS/2`, `name`, `cmap`, `hmtx`, `post`, and `kern` tables.
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import pathops
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import newTable
from fontTools.ttLib.tables._k_e_r_n import KernTable_format_0

from .phi_chancery_glyphs import (
    ASC,
    CAP,
    DESC,
    UPM,
    X_H,
    build_phi_chancery_glyphs,
    build_phi_chancery_kerning,
)


def _char_to_glyph_name(ch: str) -> str:
    if ch == " ":
        return "space"
    cp = ord(ch)
    if 0x41 <= cp <= 0x5A or 0x61 <= cp <= 0x7A:
        return ch
    if 0x30 <= cp <= 0x39:
        names = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
        return names[cp - 0x30]
    special = {
        ".": "period", ",": "comma", ":": "colon", ";": "semicolon",
        "!": "exclam", "?": "question", "-": "hyphen", "–": "endash", "—": "emdash",
        "'": "quotesingle", '"': "quotedbl", "«": "guillemotleft", "»": "guillemotright",
        "(": "parenleft", ")": "parenright", "/": "slash", "·": "periodcentered",
        "φ": "phi", "№": "numero",
    }
    if ch in special:
        return special[ch]
    return f"uni{cp:04X}"


def _rdp_open(pts: np.ndarray, tol: float) -> np.ndarray:
    """Ramer-Douglas-Peucker simplification on an open polyline."""
    if len(pts) <= 2:
        return pts
    start, end = pts[0], pts[-1]
    vec = end - start
    seg_len = float(np.linalg.norm(vec))
    if seg_len < 1e-9:
        dists = np.linalg.norm(pts - start, axis=1)
    else:
        rel = pts - start
        dists = np.abs(vec[0] * rel[:, 1] - vec[1] * rel[:, 0]) / seg_len
    idx = int(np.argmax(dists))
    if dists[idx] > tol:
        left = _rdp_open(pts[: idx + 1], tol)
        right = _rdp_open(pts[idx:], tol)
        return np.vstack([left[:-1], right])
    return np.vstack([start, end])


def _simplify_closed_ring(pts: np.ndarray, tol: float = 1.6) -> np.ndarray:
    """Simplify a closed polygon ring while preserving sharp calligraphic corners."""
    if len(pts) <= 4:
        return pts
    # Deduplicate near-identical consecutive vertices
    diffs = np.linalg.norm(np.diff(np.vstack([pts, pts[0]]), axis=0), axis=1)
    pts = pts[diffs > 0.4]
    if len(pts) <= 4:
        return pts

    # Detect sharp corner indices (turn angle > 36°)
    n = len(pts)
    corners = []
    for i in range(n):
        p_prev = pts[(i - 1) % n]
        p_curr = pts[i]
        p_next = pts[(i + 1) % n]
        v1 = p_curr - p_prev
        v2 = p_next - p_curr
        n1, n2 = np.linalg.norm(v1), np.linalg.norm(v2)
        if n1 < 1e-6 or n2 < 1e-6:
            continue
        cos_a = float(np.clip(np.dot(v1, v2) / (n1 * n2), -1.0, 1.0))
        if math.degrees(math.acos(cos_a)) > 36.0:
            corners.append(i)

    if not corners:
        # Split closed smooth loop into two halves at farthest vertex
        far = int(np.argmax(np.linalg.norm(pts - pts[0], axis=1)))
        a = _rdp_open(pts[: far + 1], tol)
        b = _rdp_open(np.vstack([pts[far:], pts[0]]), tol)
        return np.vstack([a[:-1], b[:-1]])

    # Simplify each chain between sharp corners independently
    out_chains = []
    m = len(corners)
    for k in range(m):
        i0 = corners[k]
        i1 = corners[(k + 1) % m]
        if i1 > i0:
            chain = pts[i0 : i1 + 1]
        else:
            chain = np.vstack([pts[i0:], pts[: i1 + 1]])
        simp = _rdp_open(chain, tol)
        out_chains.append(simp[:-1])
    return np.vstack(out_chains)


def _union_glyph_contours(stroke_ring_lists: List[List[np.ndarray]], clockwise: bool) -> List[np.ndarray]:
    """Boolean-union all strokes of a glyph via skia-pathops and return clean polygon rings."""
    if not stroke_ring_lists:
        return []
    merged = pathops.Path()
    for rings in stroke_ring_lists:
        sp = pathops.Path()
        for ring in rings:
            if len(ring) < 3:
                continue
            sp.moveTo(float(ring[0, 0]), float(ring[0, 1]))
            for p in ring[1:]:
                sp.lineTo(float(p[0]), float(p[1]))
            sp.close()
        merged.addPath(sp)

    merged = pathops.simplify(merged, clockwise=clockwise, fix_winding=True)
    contours: List[np.ndarray] = []
    cur: List[Tuple[float, float]] = []
    for verb, pts in merged:
        if verb == pathops.PathVerb.MOVE:
            if len(cur) >= 3:
                contours.append(np.array(cur, dtype=float))
            cur = [pts[0]]
        elif verb == pathops.PathVerb.LINE:
            cur.append(pts[0])
        elif verb == pathops.PathVerb.QUAD:
            cur.append(pts[-1])
        elif verb == pathops.PathVerb.CUBIC:
            cur.append(pts[-1])
        elif verb == pathops.PathVerb.CLOSE:
            if len(cur) >= 3:
                contours.append(np.array(cur, dtype=float))
            cur = []
    if len(cur) >= 3:
        contours.append(np.array(cur, dtype=float))
    return [_simplify_closed_ring(c, tol=1.4) for c in contours if len(c) >= 3]


def _draw_smooth_contours(pen, contours: List[np.ndarray]) -> None:
    """
    Draw simplified closed rings onto a cubic FontTools pen using smooth
    Catmull-Rom cubic curves on gentle turns and crisp lines at sharp corners.
    """
    for pts in contours:
        n = len(pts)
        if n < 3:
            continue
        # Mark sharp corners (> 34°) vs smooth curve vertices
        is_corner = [False] * n
        for i in range(n):
            v1 = pts[i] - pts[(i - 1) % n]
            v2 = pts[(i + 1) % n] - pts[i]
            l1, l2 = float(np.linalg.norm(v1)), float(np.linalg.norm(v2))
            if l1 < 1e-6 or l2 < 1e-6:
                is_corner[i] = True
            else:
                cos_a = float(np.clip(np.dot(v1, v2) / (l1 * l2), -1.0, 1.0))
                if math.degrees(math.acos(cos_a)) > 34.0:
                    is_corner[i] = True

        # Precompute unit tangents for smooth vertices
        tans = [None] * n
        for i in range(n):
            if not is_corner[i]:
                d = pts[(i + 1) % n] - pts[(i - 1) % n]
                dl = float(np.linalg.norm(d))
                if dl > 1e-6:
                    tans[i] = d / dl

        pen.moveTo((round(float(pts[0, 0])), round(float(pts[0, 1]))))
        for i in range(n):
            j = (i + 1) % n
            p0, p3 = pts[i], pts[j]
            seg_len = float(np.linalg.norm(p3 - p0))
            if (is_corner[i] and is_corner[j]) or seg_len < 4.0:
                pen.lineTo((round(float(p3[0])), round(float(p3[1]))))
            else:
                # Smooth Hermite/Catmull-Rom handle length = seg_len / 3 (clamped safely)
                h = seg_len * 0.30
                t0 = tans[i] if tans[i] is not None else (p3 - p0) / max(seg_len, 1e-6)
                t1 = tans[j] if tans[j] is not None else (p3 - p0) / max(seg_len, 1e-6)
                c1 = p0 + t0 * h
                c2 = p3 - t1 * h
                pen.curveTo(
                    (round(float(c1[0])), round(float(c1[1]))),
                    (round(float(c2[0])), round(float(c2[1]))),
                    (round(float(p3[0])), round(float(p3[1]))),
                )
        pen.closePath()


def _attach_kern_table(fb: FontBuilder, kern_pairs: Dict[Tuple[str, str], int], glyph_set: set[str]) -> None:
    filtered = {
        (_char_to_glyph_name(a), _char_to_glyph_name(b)): int(val)
        for (a, b), val in kern_pairs.items()
        if _char_to_glyph_name(a) in glyph_set and _char_to_glyph_name(b) in glyph_set
    }
    if not filtered:
        return
    kern_table = newTable("kern")
    kern_table.version = 0
    sub = KernTable_format_0()
    sub.coverage = 1  # horizontal kerning
    sub.kernTable = filtered
    kern_table.kernTables = [sub]
    fb.font["kern"] = kern_table


def _compute_bbox_lsb(contours: List[np.ndarray]) -> int:
    if not contours:
        return 0
    xs = [float(np.min(c[:, 0])) for c in contours if len(c) > 0]
    return round(min(xs)) if xs else 0


def compile_phi_chancery(out_dir: Path) -> Dict[str, Path]:
    """
    Compile `PhiChancery-Regular.otf`, `.ttf`, and `.woff2` into `out_dir`.
    Returns a mapping of format -> output Path.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    glyph_data = build_phi_chancery_glyphs()
    kern_data = build_phi_chancery_kerning()

    glyph_order = [".notdef"] + [_char_to_glyph_name(ch) for ch in glyph_data]
    cmap: Dict[int, str] = {ord(ch): _char_to_glyph_name(ch) for ch in glyph_data}
    glyph_set = set(glyph_order)

    # Pre-merge contours once per winding rule:
    #   CFF/OTF uses CCW outer / CW inner (clockwise=False)
    #   TTF     uses CW outer / CCW inner (clockwise=True)
    merged_cff: Dict[str, Tuple[int, List[np.ndarray]]] = {}
    merged_ttf: Dict[str, Tuple[int, List[np.ndarray]]] = {}

    # Simple clean .notdef box
    notdef_ring = [
        np.array([[60, 0], [440, 0], [440, 680], [60, 680]], dtype=float),
        np.array([[110, 50], [110, 630], [390, 630], [390, 50]], dtype=float),
    ]
    merged_cff[".notdef"] = (500, _union_glyph_contours([notdef_ring], clockwise=False))
    merged_ttf[".notdef"] = (500, _union_glyph_contours([notdef_ring], clockwise=True))

    for ch, (adv, strokes) in glyph_data.items():
        gname = _char_to_glyph_name(ch)
        merged_cff[gname] = (int(adv), _union_glyph_contours(strokes, clockwise=False))
        merged_ttf[gname] = (int(adv), _union_glyph_contours(strokes, clockwise=True))

    name_strings = {
        "familyName": "Phi Chancery",
        "styleName": "Regular",
        "uniqueFontIdentifier": "1.000;PHIC;PhiChancery-Regular",
        "fullName": "Phi Chancery Regular",
        "version": "Version 1.000",
        "psName": "PhiChancery-Regular",
        "designer": "AmII609 · Golden Ratio Calligraphy Lab",
        "description": "Parametric Cyrillic & Latin Chancery Italic governed by the Golden Ratio (phi = 1.618).",
        "licenseDescription": "MIT License",
    }

    # --- 1. Build OpenType CFF (.otf) ---
    fb_otf = FontBuilder(UPM, isTTF=False)
    fb_otf.setupGlyphOrder(glyph_order)
    fb_otf.setupCharacterMap(cmap)
    charstrings = {}
    metrics_otf = {}
    for gname in glyph_order:
        adv, contours = merged_cff[gname]
        pen = T2CharStringPen(adv, None)
        _draw_smooth_contours(pen, contours)
        charstrings[gname] = pen.getCharString()
        metrics_otf[gname] = (adv, _compute_bbox_lsb(contours))

    fb_otf.setupCFF(
        psName="PhiChancery-Regular",
        fontInfo={"FullName": "Phi Chancery Regular", "FamilyName": "Phi Chancery", "ItalicAngle": -8.3},
        charStringsDict=charstrings,
        privateDict={"defaultWidthX": 0, "nominalWidthX": 0},
    )
    fb_otf.setupHorizontalMetrics(metrics_otf)
    fb_otf.setupHorizontalHeader(ascent=round(ASC + 40), descent=round(DESC - 40))
    fb_otf.setupNameTable(name_strings)
    fb_otf.setupOS2(
        sTypoAscender=round(ASC),
        sTypoDescender=round(DESC),
        sTypoLineGap=round(CAP * 0.20),
        usWinAscent=round(ASC + 110),
        usWinDescent=round(abs(DESC) + 40),
        sxHeight=round(X_H),
        sCapHeight=round(CAP),
        fsSelection=0x0040,  # Italic + Regular
    )
    fb_otf.setupPost(italicAngle=-8.3)
    _attach_kern_table(fb_otf, kern_data, glyph_set)

    otf_path = out_dir / "PhiChancery-Regular.otf"
    fb_otf.save(str(otf_path))

    # --- 2. Build TrueType (.ttf) + WOFF2 (.woff2) ---
    fb_ttf = FontBuilder(UPM, isTTF=True)
    fb_ttf.setupGlyphOrder(glyph_order)
    fb_ttf.setupCharacterMap(cmap)
    glyf_dict = {}
    metrics_ttf = {}
    for gname in glyph_order:
        adv, contours = merged_ttf[gname]
        tt_pen = TTGlyphPen(None)
        cu2qu_pen = Cu2QuPen(tt_pen, max_err=1.0, reverse_direction=False)
        _draw_smooth_contours(cu2qu_pen, contours)
        glyf_dict[gname] = tt_pen.glyph()
        metrics_ttf[gname] = (adv, _compute_bbox_lsb(contours))

    fb_ttf.setupGlyf(glyf_dict)
    fb_ttf.setupHorizontalMetrics(metrics_ttf)
    fb_ttf.setupHorizontalHeader(ascent=round(ASC + 40), descent=round(DESC - 40))
    fb_ttf.setupNameTable(name_strings)
    fb_ttf.setupOS2(
        sTypoAscender=round(ASC),
        sTypoDescender=round(DESC),
        sTypoLineGap=round(CAP * 0.20),
        usWinAscent=round(ASC + 110),
        usWinDescent=round(abs(DESC) + 40),
        sxHeight=round(X_H),
        sCapHeight=round(CAP),
        fsSelection=0x0040,
    )
    fb_ttf.setupPost(italicAngle=-8.3)
    fb_ttf.setupMaxp()
    _attach_kern_table(fb_ttf, kern_data, glyph_set)

    ttf_path = out_dir / "PhiChancery-Regular.ttf"
    fb_ttf.save(str(ttf_path))

    woff2_path = out_dir / "PhiChancery-Regular.woff2"
    fb_ttf.font.flavor = "woff2"
    fb_ttf.save(str(woff2_path))

    return {
        "otf": otf_path,
        "ttf": ttf_path,
        "woff2": woff2_path,
        "glyph_count": len(glyph_order),  # type: ignore
    }
