"""
SVG Export & Unified Interactive Type Studio HTML Renderer.

Generates:
  - Standalone clean & grid SVGs for capitals (01–03) and bilingual wordmarks (01–06)
  - Unified interactive GitHub Pages studio (`docs/index.html`) featuring:
      * Live Interactive Word Composer (all 6 styles + instant SVG download)
      * 3 editorial themes (Parchment / Obsidian / Architectural Blueprint)
      * Toggleable φ construction grid overlay
      * Full bilingual gallery (01–06) & Cyrillic capital DNA gallery (01–03)
  - Clean screenshot-ready showcase boards (`_boards/`) for crisp README PNG assets
"""

from __future__ import annotations

import html
import json
import math
from pathlib import Path
from typing import Dict, List

from .math_phi import (
    BASELINE,
    CAP,
    CAP_TOP,
    CELL_H,
    CELL_W,
    INV_PHI,
    INV_PHI2,
    PHI,
    WORD_H,
    Y_DESC_D,
    Y_LOWER_PHI,
    Y_MID,
    Y_UPPER_PHI,
    golden_spiral_svg,
    slant_point,
)


# ---------------------------------------------------------------------------
# Capital Specimen SVGs (А, О, Д, Я + ОДА, ЯД)
# ---------------------------------------------------------------------------
def build_capital_grid_svg(box_w: float, slant_deg: float, angle_deg: float, char: str) -> str:
    cx = CELL_W / 2.0
    x0 = cx - box_w / 2.0
    x1 = cx + box_w / 2.0
    y0, y1 = CAP_TOP, BASELINE

    lines = []
    metrics = [
        (y0, "Cap (1.0)", False),
        (Y_UPPER_PHI, "1/φ = 0.618", True),
        (Y_LOWER_PHI, "1/φ² = 0.382", True),
        (y1, "Baseline (0)", False),
        (Y_DESC_D, "−1/φ⁴ = −0.146", True),
    ]
    for y, label, dashed in metrics:
        dash = ' stroke-dasharray="5 5"' if dashed else ""
        op = "0.52" if dashed else "0.70"
        lines.append(f'<line x1="26" y1="{y:.1f}" x2="{CELL_W - 26:.1f}" y2="{y:.1f}" stroke="var(--grid)" stroke-width="1.15" opacity="{op}"{dash}/>')
        lines.append(f'<text x="28" y="{y - 5:.1f}" fill="var(--grid-text)" font-size="12.5" font-family="ui-monospace,Consolas,monospace">{html.escape(label)}</text>')

    p00 = slant_point((x0, y0), slant_deg)
    p10 = slant_point((x1, y0), slant_deg)
    p11 = slant_point((x1, y1), slant_deg)
    p01 = slant_point((x0, y1), slant_deg)
    lines.append(
        f'<polygon points="{p00[0]:.1f},{p00[1]:.1f} {p10[0]:.1f},{p10[1]:.1f} {p11[0]:.1f},{p11[1]:.1f} {p01[0]:.1f},{p01[1]:.1f}" '
        f'fill="none" stroke="var(--grid)" stroke-width="1.35" opacity="0.68"/>'
    )

    for frac in (INV_PHI2, 0.5, INV_PHI):
        gx = x0 + box_w * frac
        pt = slant_point((gx, y0 - 16), slant_deg)
        pb = slant_point((gx, y1 + 16), slant_deg)
        op = "0.45" if frac == 0.5 else "0.35"
        lines.append(f'<line x1="{pt[0]:.1f}" y1="{pt[1]:.1f}" x2="{pb[0]:.1f}" y2="{pb[1]:.1f}" stroke="var(--grid)" stroke-width="1" stroke-dasharray="3 4" opacity="{op}"/>')

    if char == "О":
        r_outer = CAP / 2.0
        r_inner = r_outer * INV_PHI
        c = slant_point((cx, Y_MID), slant_deg)
        lines.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r_outer:.1f}" fill="none" stroke="var(--grid)" stroke-width="1" stroke-dasharray="4 4" opacity="0.48"/>')
        lines.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r_inner:.1f}" fill="none" stroke="var(--grid)" stroke-width="1" opacity="0.42"/>')
        sp = golden_spiral_svg(c[0] + 18, c[1] - 12, 8.5, turns=1.62, start_deg=-15)
        lines.append(f'<path d="{sp}" fill="none" stroke="var(--accent)" stroke-width="1.25" opacity="0.52"/>')
    elif char == "Я":
        c = slant_point((cx - 12, (CAP_TOP + Y_LOWER_PHI) / 2.0), slant_deg)
        sp = golden_spiral_svg(c[0], c[1], 7.0, turns=1.55, start_deg=110)
        lines.append(f'<path d="{sp}" fill="none" stroke="var(--accent)" stroke-width="1.25" opacity="0.48"/>')
    elif char == "А":
        ap = slant_point((cx, y0), slant_deg)
        fl = slant_point((x0 + 18, y1), slant_deg)
        fr = slant_point((x1 - 14, y1), slant_deg)
        lines.append(f'<polyline points="{fl[0]:.1f},{fl[1]:.1f} {ap[0]:.1f},{ap[1]:.1f} {fr[0]:.1f},{fr[1]:.1f}" fill="none" stroke="var(--accent)" stroke-width="1.15" stroke-dasharray="4 5" opacity="0.48"/>')
    elif char == "Д":
        rw = box_w * INV_PHI
        rx0 = cx - rw / 2.0
        rx1 = cx + rw / 2.0
        rp0 = slant_point((rx0, y0), slant_deg)
        rp1 = slant_point((rx1, y0), slant_deg)
        rp2 = slant_point((rx1, y1), slant_deg)
        rp3 = slant_point((rx0, y1), slant_deg)
        lines.append(
            f'<polygon points="{rp0[0]:.1f},{rp0[1]:.1f} {rp1[0]:.1f},{rp1[1]:.1f} {rp2[0]:.1f},{rp2[1]:.1f} {rp3[0]:.1f},{rp3[1]:.1f}" '
            f'fill="none" stroke="var(--accent)" stroke-width="1.2" stroke-dasharray="5 4" opacity="0.50"/>'
        )
        lines.append(f'<text x="{rp1[0] + 6:.1f}" y="{y0 + 15:.1f}" fill="var(--accent)" font-size="12" font-family="ui-monospace,Consolas,monospace">W/φ</text>')

    ix, iy = CELL_W - 64, 56
    if angle_deg > 0:
        rad = math.radians(angle_deg)
        dx, dy = 26 * math.cos(rad), -26 * math.sin(rad)
        lines.append(f'<circle cx="{ix}" cy="{iy}" r="24" fill="none" stroke="var(--grid)" stroke-width="1" opacity="0.45"/>')
        lines.append(f'<line x1="{ix - 24}" y1="{iy}" x2="{ix + 24}" y2="{iy}" stroke="var(--grid)" stroke-width="0.9" stroke-dasharray="2 3" opacity="0.45"/>')
        lines.append(f'<line x1="{ix - dx:.1f}" y1="{iy - dy:.1f}" x2="{ix + dx:.1f}" y2="{iy + dy:.1f}" stroke="var(--accent)" stroke-width="4.2" opacity="0.85"/>')
        lines.append(f'<text x="{ix}" y="{iy + 39}" text-anchor="middle" fill="var(--grid-text)" font-size="12" font-family="ui-monospace,Consolas,monospace">{angle_deg:.1f}°</text>')
    else:
        rad = math.radians(slant_deg)
        dx, dy = 24 * math.sin(rad), -24 * math.cos(rad)
        lines.append(f'<circle cx="{ix}" cy="{iy}" r="24" fill="none" stroke="var(--grid)" stroke-width="1" opacity="0.45"/>')
        lines.append(f'<line x1="{ix}" y1="{iy - 24}" x2="{ix}" y2="{iy + 24}" stroke="var(--grid)" stroke-width="0.9" stroke-dasharray="2 3" opacity="0.45"/>')
        lines.append(f'<line x1="{ix - dx:.1f}" y1="{iy - dy:.1f}" x2="{ix + dx:.1f}" y2="{iy + dy:.1f}" stroke="var(--accent)" stroke-width="1.9" opacity="0.85"/>')
        lines.append(f'<text x="{ix}" y="{iy + 39}" text-anchor="middle" fill="var(--grid-text)" font-size="12" font-family="ui-monospace,Consolas,monospace">{slant_deg:.1f}°</text>')

    return f'<g class="phi-grid">{"".join(lines)}</g>'


def render_capital_svg(variant: dict, char: str, standalone: bool = True, include_grid: bool = True) -> str:
    g = variant["glyphs"][char]
    paths_svg = "\n    ".join(f'<path d="{d}" fill="var(--ink)" fill-rule="evenodd"/>' for d in g["paths"])
    grid_svg = build_capital_grid_svg(g["box_w"], variant["slant_deg"], variant["angle_deg"], char) if include_grid else ""
    if standalone:
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CELL_W:.0f} {CELL_H:.0f}" width="{CELL_W:.0f}" height="{CELL_H:.0f}">\n'
            f'  <style>:root {{ --ink: #1B1815; --grid: #B28432; --grid-text: #8C6420; --accent: #A63A2B; }}</style>\n'
            f'  <rect width="{CELL_W:.0f}" height="{CELL_H:.0f}" fill="#F6F1E7"/>\n'
            f'  {grid_svg}\n'
            f'  <g class="glyph-ink">\n    {paths_svg}\n  </g>\n'
            f'</svg>\n'
        )
    return (
        f'<svg class="glyph-svg" viewBox="0 0 {CELL_W:.0f} {CELL_H:.0f}" aria-label="{html.escape(variant["title"] + " " + char)}">\n'
        f'  {grid_svg}\n'
        f'  <g class="glyph-ink">{paths_svg}</g>\n'
        f'</svg>'
    )


def render_capital_word_svg(variant: dict, word: str, standalone: bool = False) -> str:
    kerning_by_style = {
        "broad-nib":   {("О", "Д"): -12, ("Д", "А"): -42, ("Я", "Д"): -6},
        "pointed-pen": {("О", "Д"): 12,  ("Д", "А"): -18, ("Я", "Д"): 18},
        "brush":       {("О", "Д"): -14, ("Д", "А"): -42, ("Я", "Д"): -6},
    }
    kerning = kerning_by_style.get(variant["id"], {})
    x = 56.0
    groups = []
    for i, ch in enumerate(word):
        g = variant["glyphs"][ch]
        if i > 0:
            x += kerning.get((word[i - 1], ch), 0.0)
        dx = x - (CELL_W - g["advance"]) / 2.0
        paths_svg = "".join(f'<path d="{d}" fill="var(--ink)" fill-rule="evenodd"/>' for d in g["paths"])
        groups.append(f'<g transform="translate({dx:.1f}, 0)">{paths_svg}</g>')
        x += g["advance"]
    total_w = x + 56.0
    guides = (
        f'<g class="phi-grid">'
        f'<line x1="20" y1="{CAP_TOP:.1f}" x2="{total_w - 20:.1f}" y2="{CAP_TOP:.1f}" stroke="var(--grid)" stroke-width="1" opacity="0.45"/>'
        f'<line x1="20" y1="{Y_LOWER_PHI:.1f}" x2="{total_w - 20:.1f}" y2="{Y_LOWER_PHI:.1f}" stroke="var(--grid)" stroke-width="1" stroke-dasharray="5 5" opacity="0.38"/>'
        f'<line x1="20" y1="{BASELINE:.1f}" x2="{total_w - 20:.1f}" y2="{BASELINE:.1f}" stroke="var(--grid)" stroke-width="1.2" opacity="0.55"/>'
        f'<line x1="20" y1="{Y_DESC_D:.1f}" x2="{total_w - 20:.1f}" y2="{Y_DESC_D:.1f}" stroke="var(--grid)" stroke-width="1" stroke-dasharray="4 5" opacity="0.35"/>'
        f'</g>'
    )
    if standalone:
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w:.0f} {CELL_H:.0f}" width="{total_w:.0f}" height="{CELL_H:.0f}">\n'
            f'  <style>:root {{ --ink: #1B1815; --grid: #B28432; --accent: #A63A2B; }}</style>\n'
            f'  <rect width="{total_w:.0f}" height="{CELL_H:.0f}" fill="#F6F1E7"/>\n'
            f'  {guides}\n'
            f'  <g class="glyph-ink">{"".join(groups)}</g>\n'
            f'</svg>\n'
        )
    return (
        f'<svg class="word-svg" viewBox="0 0 {total_w:.0f} {CELL_H:.0f}" aria-label="{html.escape(word)}">'
        f'{guides}<g class="glyph-ink">{"".join(groups)}</g></svg>'
    )


# ---------------------------------------------------------------------------
# Bilingual Wordmark SVGs (Kadoorie / Кадури + Arbitrary Words)
# ---------------------------------------------------------------------------
def compose_bilingual_svg(
    variant: dict,
    word: str,
    standalone: bool = False,
    include_grid: bool = True,
    svg_id: str | None = None,
) -> str:
    x = 132.0
    groups = []
    kern = variant["kern"]
    glyphs = variant["glyphs"]
    for i, ch in enumerate(word):
        if ch not in glyphs:
            continue
        if i > 0 and word[i - 1] in glyphs:
            x += kern.get((word[i - 1], ch), 0.0)
        paths_svg = "".join(f'<path d="{d}" fill="var(--ink)" fill-rule="evenodd"/>' for d in glyphs[ch]["paths"])
        groups.append(f'<g transform="translate({x:.1f}, 0)">{paths_svg}</g>')
        x += float(glyphs[ch]["adv"])
    total_w = max(x + 104.0, 420.0)

    guides = ""
    if include_grid:
        lines = [
            (CAP_TOP, "Cap", False),
            (variant["x_y"], variant["x_lbl"], True),
            (BASELINE, "0", False),
            (variant["desc_y"], variant["desc_lbl"], True),
        ]
        parts = []
        for y, lbl, dashed in lines:
            dash = ' stroke-dasharray="6 5"' if dashed else ""
            op = "0.52" if dashed else "0.70"
            parts.append(f'<line x1="24" y1="{y:.1f}" x2="{total_w - 24:.1f}" y2="{y:.1f}" stroke="var(--grid)" stroke-width="1.2" opacity="{op}"{dash}/>')
            parts.append(f'<text x="26" y="{y - 6:.1f}" fill="var(--grid-text)" font-size="14" font-family="ui-monospace,Consolas,monospace">{html.escape(lbl)}</text>')
        guides = f'<g class="phi-grid">{"".join(parts)}</g>'

    if standalone:
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w:.0f} {WORD_H:.0f}" width="{total_w:.0f}" height="{WORD_H:.0f}">\n'
            f'  <style>:root {{ --ink: #1B1815; --grid: #B28432; --grid-text: #8C6420; }}</style>\n'
            f'  <rect width="{total_w:.0f}" height="{WORD_H:.0f}" fill="#F6F1E7"/>\n'
            f'  {guides}\n'
            f'  <g class="glyph-ink">{"".join(groups)}</g>\n'
            f'</svg>\n'
        )
    id_attr = f' id="{svg_id}"' if svg_id else ""
    return (
        f'<svg{id_attr} class="word-svg" viewBox="0 0 {total_w:.0f} {WORD_H:.0f}" aria-label="{html.escape(word)}">'
        f'{guides}<g class="glyph-ink">{"".join(groups)}</g></svg>'
    )


# ---------------------------------------------------------------------------
# Unified Interactive GitHub Pages Type Studio (`docs/index.html`)
# ---------------------------------------------------------------------------
SHARED_CSS = """
    @font-face {
      font-family: "Phi Chancery";
      src: url("fonts/PhiChancery-Regular.woff2") format("woff2"),
           url("fonts/PhiChancery-Regular.ttf") format("truetype");
      font-weight: 400;
      font-style: normal;
      font-display: swap;
    }

    :root {
      --bg: #F6F1E7; --surface: #EFE8D9; --card: #FAF7F0;
      --ink: #1B1815; --muted: #64594B; --border: #DDD2BE;
      --grid: #B28432; --grid-text: #8C6420; --accent: #A63A2B;
      --badge-bg: #E8DEC9;
    }
    body[data-theme="obsidian"] {
      --bg: #12100E; --surface: #1B1814; --card: #211D18;
      --ink: #F2EBE0; --muted: #A99B87; --border: #332D26;
      --grid: #D4A44B; --grid-text: #CFA14A; --accent: #E26A56;
      --badge-bg: #2A251F;
    }
    body[data-theme="blueprint"] {
      --bg: #0D1B2A; --surface: #132539; --card: #162C44;
      --ink: #EEF4FA; --muted: #93AEC9; --border: #254466;
      --grid: #56B4E9; --grid-text: #7CC8F2; --accent: #F4B942;
      --badge-bg: #1B3654;
    }
    body.hide-grid .phi-grid { opacity: 0; transition: opacity 0.25s ease; }
    .phi-grid { opacity: 1; transition: opacity 0.25s ease; }

    * { box-sizing: border-box; }
    html { scroll-behavior: smooth; }
    body {
      margin: 0; background: var(--bg); color: var(--ink);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", sans-serif;
      line-height: 1.55;
      transition: background 0.2s ease, color 0.2s ease;
    }
    a { color: var(--accent); text-decoration: none; }
    a:hover { text-decoration: underline; }
    .wrap { max-width: 1360px; margin: 0 auto; padding: 0 26px; }

    /* Sticky Topbar */
    .topbar {
      position: sticky; top: 0; z-index: 40;
      background: color-mix(in srgb, var(--bg) 88%, transparent);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
    }
    .topbar-inner {
      display: flex; align-items: center; justify-content: space-between;
      gap: 16px; padding: 13px 0; flex-wrap: wrap;
    }
    .brand {
      display: flex; align-items: baseline; gap: 10px;
      font-family: Georgia, "Times New Roman", serif; font-size: 20px; color: var(--ink);
    }
    .brand .phi-mark { color: var(--accent); font-size: 24px; }
    .nav-links { display: flex; gap: 18px; font-size: 13.5px; color: var(--muted); }
    .nav-links a { color: var(--muted); }
    .nav-links a:hover { color: var(--ink); text-decoration: none; }
    .controls { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }

    button, .btn {
      appearance: none; border: 1px solid var(--border); background: var(--card); color: var(--ink);
      padding: 7px 13px; border-radius: 999px; font-size: 12.5px; cursor: pointer;
      transition: all 0.15s ease; font-family: inherit; display: inline-flex; align-items: center; gap: 6px;
    }
    button:hover, .btn:hover { border-color: var(--grid); text-decoration: none; }
    button.active { background: var(--ink); color: var(--bg); border-color: var(--ink); }

    /* Hero */
    .hero { padding: 48px 0 36px; border-bottom: 1px solid var(--border); }
    .hero-eyebrow {
      font-family: ui-monospace, Consolas, monospace; font-size: 12px;
      text-transform: uppercase; letter-spacing: 0.12em; color: var(--accent); margin-bottom: 10px;
    }
    h1 {
      margin: 0 0 12px; font-family: Georgia, "Times New Roman", serif;
      font-weight: 400; font-size: clamp(32px, 4.4vw, 52px); line-height: 1.12; letter-spacing: -0.015em;
    }
    .hero-lead { margin: 0 0 26px; color: var(--muted); font-size: 16px; max-width: 780px; }

    .hero-stage {
      background: var(--surface); border: 1px solid var(--border); border-radius: 20px; padding: 20px;
    }
    .hero-tabs { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 14px; }
    .hero-pair { display: grid; grid-template-columns: 1.24fr 1fr; gap: 14px; }

    /* Math Strip */
    .section { padding: 44px 0 16px; }
    .section-head { margin-bottom: 22px; }
    .section-eyebrow {
      font-family: ui-monospace, Consolas, monospace; font-size: 11.5px;
      text-transform: uppercase; letter-spacing: 0.12em; color: var(--accent);
    }
    h2.sec-title {
      margin: 4px 0 6px; font-family: Georgia, serif; font-weight: 400; font-size: 30px;
    }
    .sec-lead { margin: 0; color: var(--muted); font-size: 14.5px; max-width: 820px; }

    .math-grid {
      display: grid; grid-template-columns: repeat(auto-fit, minmax(195px, 1fr)); gap: 12px;
    }
    .math-card {
      background: var(--surface); border: 1px solid var(--border); border-radius: 14px; padding: 14px 16px;
    }
    .math-card .k { font-size: 11px; text-transform: uppercase; letter-spacing: 0.08em; color: var(--muted); }
    .math-card .v { font-family: ui-monospace, Consolas, monospace; font-size: 16px; margin: 3px 0; color: var(--ink); }
    .math-card .d { font-size: 12.5px; color: var(--muted); }

    /* Real Font Live Type Tester */
    .type-tester {
      background: var(--surface); border: 1px solid var(--border); border-radius: 18px; padding: 24px 26px;
    }
    .tt-controls {
      display: flex; gap: 14px; flex-wrap: wrap; align-items: center; justify-content: space-between;
      margin-bottom: 14px; padding-bottom: 14px; border-bottom: 1px solid var(--border);
    }
    .tt-sliders { display: flex; gap: 18px; flex-wrap: wrap; align-items: center; }
    .tt-slider { display: flex; align-items: center; gap: 8px; font-size: 12px; color: var(--muted); font-family: ui-monospace, Consolas, monospace; }
    .tt-slider input[type="range"] { width: 110px; accent-color: var(--accent); }
    .tt-downloads { display: flex; gap: 8px; flex-wrap: wrap; }
    .tt-dl {
      background: var(--ink); color: var(--bg); border-color: var(--ink); font-weight: 500;
    }
    .tt-dl:hover { opacity: 0.88; color: var(--bg); }
    .tt-editor {
      width: 100%; min-height: 170px; resize: vertical;
      background: var(--card); color: var(--ink); border: 1px solid var(--border);
      border-radius: 14px; padding: 22px 24px; outline: none;
      font-family: "Phi Chancery", Georgia, serif;
      font-size: 52px; line-height: 1.35; letter-spacing: 0.01em;
    }
    .tt-editor:focus { border-color: var(--grid); }
    .tt-meta {
      margin: 10px 0 0; font-size: 12px; color: var(--muted);
      font-family: ui-monospace, Consolas, monospace;
      display: flex; justify-content: space-between; flex-wrap: wrap; gap: 8px;
    }

    /* Interactive Playground */
    .playground {
      background: var(--surface); border: 1px solid var(--border); border-radius: 18px; padding: 22px 24px;
    }
    .pg-toolbar {
      display: flex; gap: 10px; flex-wrap: wrap; align-items: center; margin-bottom: 14px;
    }
    .pg-input {
      flex: 1 1 220px; min-width: 180px;
      background: var(--card); color: var(--ink); border: 1px solid var(--border);
      border-radius: 12px; padding: 10px 14px; font-size: 16px; font-family: Georgia, serif;
      outline: none;
    }
    .pg-input:focus { border-color: var(--grid); }
    .pg-presets { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 14px; }
    .pg-chip {
      padding: 4px 11px; font-size: 12px; border-radius: 999px;
      background: var(--badge-bg); border: 1px solid var(--border); color: var(--ink); cursor: pointer;
    }
    .pg-chip:hover { border-color: var(--grid); }
    .pg-stage {
      background: var(--card); border: 1px solid var(--border); border-radius: 14px;
      padding: 12px 18px 8px; min-height: 220px; display: flex; align-items: center; justify-content: center;
    }
    .pg-hint { margin: 10px 0 0; font-size: 12px; color: var(--muted); font-family: ui-monospace, Consolas, monospace; }

    /* Variant Cards */
    .variant {
      background: var(--surface); border: 1px solid var(--border); border-radius: 18px;
      padding: 24px 26px; margin-bottom: 24px;
    }
    .variant-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 16px; flex-wrap: wrap; margin-bottom: 16px; }
    .variant-title-group { display: flex; gap: 16px; align-items: flex-start; }
    .variant-index { font-family: Georgia, serif; font-size: 36px; line-height: 1; color: var(--accent); min-width: 46px; }
    h3 { margin: 0 0 4px; font-family: Georgia, serif; font-weight: 400; font-size: 23px; }
    h3 .subtitle { color: var(--muted); font-size: 15.5px; }
    .tagline { margin: 0 0 10px; color: var(--muted); font-size: 14px; max-width: 820px; }
    .badges { display: flex; flex-wrap: wrap; gap: 7px; }
    .badge {
      background: var(--badge-bg); border: 1px solid var(--border);
      border-radius: 999px; padding: 3px 11px; font-size: 11.5px;
    }
    .word-stack { display: grid; grid-template-columns: 1.24fr 1fr; gap: 14px; }
    .word-card {
      background: var(--card); border: 1px solid var(--border); border-radius: 14px;
      padding: 10px 14px 6px; position: relative;
    }
    .card-top {
      display: flex; justify-content: space-between; align-items: center; margin-bottom: 2px;
    }
    .word-label {
      font-family: ui-monospace, Consolas, monospace; font-size: 11px;
      letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted);
    }
    .dl-btn { padding: 3px 9px; font-size: 11px; }
    .word-svg { width: 100%; height: auto; display: block; }

    .glyph-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px; margin-bottom: 14px; }
    .glyph-card { background: var(--card); border: 1px solid var(--border); border-radius: 14px; overflow: hidden; }
    .glyph-label {
      display: flex; justify-content: space-between; padding: 8px 13px 0;
      font-size: 12px; color: var(--muted); font-family: ui-monospace, Consolas, monospace;
    }
    .glyph-svg { width: 100%; height: auto; display: block; }
    .cap-words { display: grid; grid-template-columns: 1.55fr 1fr; gap: 14px; }
    .cap-words .word-svg { max-height: 215px; }

    footer {
      margin-top: 56px; padding: 26px 0 48px; border-top: 1px solid var(--border);
      color: var(--muted); font-size: 13.5px; display: flex; justify-content: space-between; flex-wrap: wrap; gap: 12px;
    }
    @media (max-width: 960px) {
      .hero-pair, .word-stack, .cap-words { grid-template-columns: 1fr; }
      .glyph-grid { grid-template-columns: repeat(2, 1fr); }
      .nav-links { display: none; }
    }
"""


def build_studio_html(capitals: List[dict], bilingual: List[dict]) -> str:
    # Serialize bilingual glyph paths & kerning for live client-side playground!
    pg_data: Dict[str, dict] = {}
    for v in bilingual:
        pg_data[v["id"]] = {
            "num": v["num"],
            "title": v["title"],
            "x_y": v["x_y"],
            "desc_y": v["desc_y"],
            "x_lbl": v["x_lbl"],
            "desc_lbl": v["desc_lbl"],
            "glyphs": {ch: {"adv": g["adv"], "paths": g["paths"]} for ch, g in v["glyphs"].items()},
            "kern": {f"{a}{b}": val for (a, b), val in v["kern"].items()},
        }
    pg_json = json.dumps(pg_data, ensure_ascii=False)

    # Hero default panels (styles 04, 06, 01, 02, 05, 03)
    hero_order = ["swash-display", "chancery", "broad-nib", "spencerian", "pointed-pen", "brush"]
    by_id = {v["id"]: v for v in bilingual}
    hero_tabs_html = "".join(
        f'<button class="hero-tab{" active" if i == 0 else ""}" data-hero="{sid}">{by_id[sid]["num"]} · {html.escape(by_id[sid]["title"])}</button>'
        for i, sid in enumerate(hero_order)
    )
    hero_panels_html = "".join(
        f'''<div class="hero-pair" data-hero-panel="{sid}" style="display:{"grid" if i == 0 else "none"}">
          <div class="word-card"><div class="card-top"><span class="word-label">Latin · Kadoorie</span></div>{compose_bilingual_svg(by_id[sid], "Kadoorie")}</div>
          <div class="word-card"><div class="card-top"><span class="word-label">Кириллица · Кадури</span></div>{compose_bilingual_svg(by_id[sid], "Кадури")}</div>
        </div>'''
        for i, sid in enumerate(hero_order)
    )

    # Bilingual gallery (01–06)
    bilingual_cards = []
    for v in bilingual:
        lat_id = f"svg-{v['id']}-lat"
        cyr_id = f"svg-{v['id']}-cyr"
        bilingual_cards.append(f'''
        <article class="variant" id="style-{v['id']}">
          <div class="variant-head">
            <div class="variant-title-group">
              <div class="variant-index">{v['num']}</div>
              <div>
                <h3>{html.escape(v['title'])} <span class="subtitle">— {html.escape(v['subtitle'])}</span></h3>
                <p class="tagline">{html.escape(v['desc'])}</p>
                <div class="badges">
                  <span class="badge">Контраст: <b>{html.escape(v['contrast'])}</b></span>
                  <span class="badge">{html.escape(v['angle_label'])}</span>
                  <span class="badge">x-height: <b>{html.escape(v['x_lbl'])}</b></span>
                  <span class="badge">Descender: <b>{html.escape(v['desc_lbl'])}</b></span>
                </div>
              </div>
            </div>
          </div>
          <div class="word-stack">
            <div class="word-card">
              <div class="card-top">
                <span class="word-label">Latin · Kadoorie</span>
                <button class="dl-btn" onclick="downloadSvg('{lat_id}', '{v['id']}_Kadoorie.svg')">↓ SVG</button>
              </div>
              {compose_bilingual_svg(v, "Kadoorie", svg_id=lat_id)}
            </div>
            <div class="word-card">
              <div class="card-top">
                <span class="word-label">Кириллица · Кадури</span>
                <button class="dl-btn" onclick="downloadSvg('{cyr_id}', '{v['id']}_Kaduri.svg')">↓ SVG</button>
              </div>
              {compose_bilingual_svg(v, "Кадури", svg_id=cyr_id)}
            </div>
          </div>
        </article>''')

    # Cyrillic Capital DNA (01–03)
    capital_cards = []
    for v in capitals:
        glyphs_html = "".join(
            f'''<div class="glyph-card">
              <div class="glyph-label"><span>{ch}</span><span>φ-сетка</span></div>
              {render_capital_svg(v, ch, standalone=False, include_grid=True)}
            </div>'''
            for ch in ("А", "О", "Д", "Я")
        )
        capital_cards.append(f'''
        <article class="variant" id="cap-{v['id']}">
          <div class="variant-head">
            <div class="variant-title-group">
              <div class="variant-index">{v['num']}</div>
              <div>
                <h3>{html.escape(v['title'])} <span class="subtitle">— {html.escape(v['subtitle'])}</span></h3>
                <p class="tagline">{html.escape(v['tagline'])}</p>
                <div class="badges">
                  <span class="badge">Контраст: <b>{html.escape(v['contrast'])}</b></span>
                  <span class="badge">{html.escape(v['angle_label'])}</span>
                  <span class="badge">А / Я: <b>H/φ²</b></span>
                  <span class="badge">Ножки Д: <b>−H/φ⁴</b></span>
                </div>
              </div>
            </div>
          </div>
          <div class="glyph-grid">{glyphs_html}</div>
          <div class="cap-words">
            <div class="word-card"><span class="word-label">Слово · ОДА</span>{render_capital_word_svg(v, "ОДА")}</div>
            <div class="word-card"><span class="word-label">Слово · ЯД</span>{render_capital_word_svg(v, "ЯД")}</div>
          </div>
        </article>''')

    pg_style_btns = "".join(
        f'<button class="pg-style-btn{" active" if v["id"] == "chancery" else ""}" data-style="{v["id"]}">{v["num"]} · {html.escape(v["title"])}</button>'
        for v in bilingual
    )
    presets = ["Kadoorie", "Кадури", "adore", "radio", "idea", "road", "орда", "удар", "ода", "род", "дар", "руда"]
    preset_chips = "".join(f'<button class="pg-chip" onclick="setPreset(\'{w}\')">{w}</button>' for w in presets)

    return f'''<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width,initial-scale=1"/>
  <title>Golden Ratio Calligraphy (φ) — Cyrillic &amp; Latin Type Lab</title>
  <style>{SHARED_CSS}</style>
</head>
<body data-theme="parchment">
  <nav class="topbar">
    <div class="wrap topbar-inner">
      <div class="brand"><span class="phi-mark">φ</span><span>Golden Calligraphy</span></div>
      <div class="nav-links">
        <a href="#font-live">Шрифт Phi Chancery</a>
        <a href="#math">Математика φ</a>
        <a href="#playground">SVG-песочница</a>
        <a href="#bilingual">6 стилей</a>
        <a href="#capitals">А·О·Д·Я</a>
      </div>
      <div class="controls">
        <button id="gridBtn" class="active" onclick="this.classList.toggle('active'); document.body.classList.toggle('hide-grid');">Сетка φ</button>
        <button class="theme-btn active" data-set-theme="parchment">Пергамент</button>
        <button class="theme-btn" data-set-theme="obsidian">Обсидиан</button>
        <button class="theme-btn" data-set-theme="blueprint">Чертёж</button>
      </div>
    </div>
  </nav>

  <main class="wrap">
    <section class="hero">
      <div class="hero-eyebrow">Parametric Typography · φ = 1.6180339887 · Cyrillic &amp; Latin</div>
      <h1>Каллиграфия на законах<br/>золотого сечения</h1>
      <p class="hero-lead">
        Исследовательская типографическая лаборатория: 6 каллиграфических систем для кириллицы и латиницы,
        где вертикальные полосы, углы пера, наклон, контраст штрихов и оптические свесы выведены аналитически из степеней <b>φ</b>
        и рассчитаны через точную огибающую Минковского.
      </p>
      <div class="hero-stage">
        <div class="hero-tabs">{hero_tabs_html}</div>
        {hero_panels_html}
      </div>
    </section>

    <section class="section" id="font-live">
      <div class="section-head">
        <div class="section-eyebrow">Installable OpenType Release · 149 Glyphs · Cyrillic + Latin</div>
        <h2 class="sec-title">Живой тест шрифта Phi Chancery (OTF / TTF / WOFF2)</h2>
        <p class="sec-lead">Настоящий скомпилированный шрифт (полная кириллица <b>А–Я, а–я, Ёё</b>, латиница <b>A–Z, a–z</b>, цифры, пунктуация и кернинг) с булевым объединением контуров и оптической компенсацией. Печатай любой текст прямо здесь или скачивай шрифт.</p>
      </div>
      <div class="type-tester">
        <div class="tt-controls">
          <div class="tt-sliders">
            <label class="tt-slider">Кегль <input id="ttSize" type="range" min="18" max="112" value="50"/> <span id="ttSizeVal">50px</span></label>
            <label class="tt-slider">Интерлиньяж <input id="ttLead" type="range" min="110" max="180" value="136"/> <span id="ttLeadVal">1.36</span></label>
            <label class="tt-slider">Трекинг <input id="ttTrack" type="range" min="-30" max="120" value="10"/> <span id="ttTrackVal">0.01em</span></label>
          </div>
          <div class="tt-downloads">
            <a class="btn tt-dl" href="fonts/PhiChancery-Regular.otf" download>↓ Скачать .OTF</a>
            <a class="btn" href="fonts/PhiChancery-Regular.ttf" download>↓ .TTF</a>
            <a class="btn" href="fonts/PhiChancery-Regular.woff2" download>↓ .WOFF2</a>
          </div>
        </div>
        <div class="pg-presets">
          <button class="pg-chip" onclick="setFontSample('pushkin')">Пушкин</button>
          <button class="pg-chip" onclick="setFontSample('pangram_ru')">Русская панграмма</button>
          <button class="pg-chip" onclick="setFontSample('pangram_en')">English Pangram</button>
          <button class="pg-chip" onclick="setFontSample('kadoorie')">Kadoorie · Кадури</button>
          <button class="pg-chip" onclick="setFontSample('alphabet')">Полный алфавит</button>
        </div>
        <textarea id="ttEditor" class="tt-editor" spellcheck="false">Kadoorie · Кадури · Золотое сечение φ
Я помню чудное мгновенье: передо мной явилась ты, как мимолётное виденье, как гений чистой красоты.</textarea>
        <div class="tt-meta">
          <span>PhiChancery-Regular · 1000 UPM · nib atan(1/√φ)=38.2° · slant 8.3° · contrast φ³·¹ (4.44:1)</span>
          <span>Beier / Noordzij / Knuth / Blokland optical compensations</span>
        </div>
      </div>
    </section>

    <section class="section" id="math">
      <div class="section-head">
        <div class="section-eyebrow">Mathematical Architecture</div>
        <h2 class="sec-title">Единая шкала пропорций φ</h2>
        <p class="sec-lead">Вместо декоративных спиралей поверх готового шрифта вся анатомия знаков привязана к геометрическим прогрессиям φ и доведена оптическими компенсаторами.</p>
      </div>
      <div class="math-grid">
        <div class="math-card"><div class="k">Полосы прописных</div><div class="v">φ⁻² : φ⁻³ : φ⁻²</div><div class="d">0.382 + 0.236 + 0.382 = 1.000 · общая ось для А и Я</div></div>
        <div class="math-card"><div class="k">Прогрессия строчных</div><div class="v">φ⁻¹ : φ⁻² : φ⁻³</div><div class="d">x-height (0.618), верхние выносные (0.382), нижние (0.236)</div></div>
        <div class="math-card"><div class="k">Оптический свес</div><div class="v">1 / φ⁸ = 2.13%</div><div class="d">Классический overshoot для овалов О, о, a, d, e, р</div></div>
        <div class="math-card"><div class="k">Вес строчных</div><div class="v">φ⁻⁰·²⁵ ≈ 0.887</div><div class="d">Оптическое облегчение штриха строчных к прописным</div></div>
        <div class="math-card"><div class="k">Углы широкого пера</div><div class="v">31.7° / 38.2°</div><div class="d">atan(1/φ) — диагональ золотого прямоуг.; atan(1/√φ) — Кеплер</div></div>
        <div class="math-card"><div class="k">Лестница контраста</div><div class="v">φ² → φ⁴·⁵</div><div class="d">От 2.62:1 (кисть) и 4.24:1 (перо) до 8.71:1 (Спенсериан)</div></div>
      </div>
    </section>

    <section class="section" id="playground">
      <div class="section-head">
        <div class="section-eyebrow">Interactive Composer</div>
        <h2 class="sec-title">Живая песочница + экспорт SVG</h2>
        <p class="sec-lead">Выбери стиль, введи слово из доступного набора глифов или кликни по пресету — и скачай готовый векторный SVG.</p>
      </div>
      <div class="playground">
        <div class="pg-toolbar">
          <input id="pgInput" class="pg-input" type="text" value="Kadoorie" placeholder="Введи слово..."/>
          <button onclick="downloadSvg('pgSvg', 'golden_' + currentStyle + '_' + (document.getElementById('pgInput').value || 'word') + '.svg')">↓ Скачать SVG</button>
        </div>
        <div class="pg-toolbar">{pg_style_btns}</div>
        <div class="pg-presets">{preset_chips}</div>
        <div class="pg-stage" id="pgStage"></div>
        <p class="pg-hint">Доступные глифы в песочнице: Latin [K, a, d, o, r, i, e] · Кириллица [К, а, д, о, у, р, и]</p>
      </div>
    </section>

    <section class="section" id="bilingual">
      <div class="section-head">
        <div class="section-eyebrow">Bilingual Specimen · Styles 01–06</div>
        <h2 class="sec-title">Латиница и кириллица в шести характерах</h2>
        <p class="sec-lead">Базовые инструменты (01–03) и утончённые каллиграфические направления (04–06) на примере пары <b>Kadoorie / Кадури</b>.</p>
      </div>
      {"".join(bilingual_cards)}
    </section>

    <section class="section" id="capitals">
      <div class="section-head">
        <div class="section-eyebrow">Cyrillic Capital DNA · Styles 01–03</div>
        <h2 class="sec-title">Анатомия прописных А · О · Д · Я</h2>
        <p class="sec-lead">Четыре опорных знака, задающих ДНК кириллической гарнитуры: диагонали и перекладина (А), овал и свес (О), архитектура ножек (Д) и динамика (Я).</p>
      </div>
      {"".join(capital_cards)}
    </section>

    <footer>
      <div><b>Golden Ratio Calligraphy (φ)</b> · Parametric Cyrillic &amp; Latin Type Lab</div>
      <div>Python + NumPy · Analytical Minkowski Envelopes · MIT License</div>
    </footer>
  </main>

  <script>
    const PG_DATA = {pg_json};
    const CAP_TOP = {CAP_TOP:.1f};
    const BASELINE = {BASELINE:.1f};
    const WORD_H = {WORD_H:.1f};
    let currentStyle = "chancery";

    // Theme switching
    document.querySelectorAll(".theme-btn").forEach(btn => {{
      btn.addEventListener("click", () => {{
        document.querySelectorAll(".theme-btn").forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        document.body.setAttribute("data-theme", btn.dataset.setTheme);
      }});
    }});

    // Hero style switcher
    document.querySelectorAll(".hero-tab").forEach(tab => {{
      tab.addEventListener("click", () => {{
        document.querySelectorAll(".hero-tab").forEach(t => t.classList.remove("active"));
        tab.classList.add("active");
        const target = tab.dataset.hero;
        document.querySelectorAll("[data-hero-panel]").forEach(p => {{
          p.style.display = p.dataset.heroPanel === target ? "grid" : "none";
        }});
      }});
    }});

    // Playground composer
    function renderPlayground() {{
      const word = document.getElementById("pgInput").value || "Kadoorie";
      const st = PG_DATA[currentStyle];
      let x = 132;
      let prev = null;
      const groups = [];
      for (const ch of word) {{
        const glyph = st.glyphs[ch] || st.glyphs[ch.toLowerCase()] || st.glyphs[ch.toUpperCase()];
        if (!glyph) continue;
        if (prev) {{
          x += st.kern[prev + ch] || 0;
        }}
        const paths = glyph.paths.map(d => `<path d="${{d}}" fill="var(--ink)" fill-rule="evenodd"/>`).join("");
        groups.push(`<g transform="translate(${{x.toFixed(1)}}, 0)">${{paths}}</g>`);
        x += glyph.adv;
        prev = ch;
      }}
      const totalW = Math.max(x + 104, 480);
      const lines = [
        [CAP_TOP, "Cap", false],
        [st.x_y, st.x_lbl, true],
        [BASELINE, "0", false],
        [st.desc_y, st.desc_lbl, true],
      ];
      const guides = lines.map(([y, lbl, dashed]) => {{
        const dash = dashed ? ' stroke-dasharray="6 5"' : "";
        const op = dashed ? "0.52" : "0.70";
        return `<line x1="24" y1="${{y.toFixed(1)}}" x2="${{(totalW - 24).toFixed(1)}}" y2="${{y.toFixed(1)}}" stroke="var(--grid)" stroke-width="1.2" opacity="${{op}}"${{dash}}/>` +
               `<text x="26" y="${{(y - 6).toFixed(1)}}" fill="var(--grid-text)" font-size="14" font-family="ui-monospace,Consolas,monospace">${{lbl}}</text>`;
      }}).join("");

      document.getElementById("pgStage").innerHTML =
        `<svg id="pgSvg" class="word-svg" viewBox="0 0 ${{totalW.toFixed(0)}} ${{WORD_H.toFixed(0)}}" style="max-height:310px">` +
        `<g class="phi-grid">${{guides}}</g><g class="glyph-ink">${{groups.join("")}}</g></svg>`;
    }}

    document.getElementById("pgInput").addEventListener("input", renderPlayground);
    document.querySelectorAll(".pg-style-btn").forEach(btn => {{
      btn.addEventListener("click", () => {{
        document.querySelectorAll(".pg-style-btn").forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        currentStyle = btn.dataset.style;
        // Live Phi Chancery font tester controls
    const FONT_SAMPLES = {{
      pushkin: "Я помню чудное мгновенье:\nпередо мной явилась ты,\nкак мимолётное виденье,\nкак гений чистой красоты.",
      pangram_ru: "Съешь же ещё этих мягких французских булок, да выпей чаю.\n1509 · 1522 · 2026 — φ = 1.618",
      pangram_en: "The quick brown fox jumps over the lazy dog.\nGolden proportions & optical harmony — № 1.618",
      kadoorie: "Kadoorie · Кадури · Золотое сечение φ\n«Искусство пропорций и живой каллиграфии»",
      alphabet: "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ\nабвгдеёжзийклмнопрстуфхцчшщъыьэюя\nABCDEFGHIJKLMNOPQRSTUVWXYZ\nabcdefghijklmnopqrstuvwxyz · 0123456789"
    }};
    function setFontSample(key) {{
      document.getElementById("ttEditor").value = FONT_SAMPLES[key] || "";
    }}
    const ttEditor = document.getElementById("ttEditor");
    document.getElementById("ttSize").addEventListener("input", e => {{
      ttEditor.style.fontSize = e.target.value + "px";
      document.getElementById("ttSizeVal").textContent = e.target.value + "px";
    }});
    document.getElementById("ttLead").addEventListener("input", e => {{
      const v = (e.target.value / 100).toFixed(2);
      ttEditor.style.lineHeight = v;
      document.getElementById("ttLeadVal").textContent = v;
    }});
    document.getElementById("ttTrack").addEventListener("input", e => {{
      const v = (e.target.value / 1000).toFixed(2) + "em";
      ttEditor.style.letterSpacing = v;
      document.getElementById("ttTrackVal").textContent = v;
    }});

    renderPlayground();
      }});
    }});

    function setPreset(w) {{
      document.getElementById("pgInput").value = w;
      // Live Phi Chancery font tester controls
    const FONT_SAMPLES = {{
      pushkin: "Я помню чудное мгновенье:\nпередо мной явилась ты,\nкак мимолётное виденье,\nкак гений чистой красоты.",
      pangram_ru: "Съешь же ещё этих мягких французских булок, да выпей чаю.\n1509 · 1522 · 2026 — φ = 1.618",
      pangram_en: "The quick brown fox jumps over the lazy dog.\nGolden proportions & optical harmony — № 1.618",
      kadoorie: "Kadoorie · Кадури · Золотое сечение φ\n«Искусство пропорций и живой каллиграфии»",
      alphabet: "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ\nабвгдеёжзийклмнопрстуфхцчшщъыьэюя\nABCDEFGHIJKLMNOPQRSTUVWXYZ\nabcdefghijklmnopqrstuvwxyz · 0123456789"
    }};
    function setFontSample(key) {{
      document.getElementById("ttEditor").value = FONT_SAMPLES[key] || "";
    }}
    const ttEditor = document.getElementById("ttEditor");
    document.getElementById("ttSize").addEventListener("input", e => {{
      ttEditor.style.fontSize = e.target.value + "px";
      document.getElementById("ttSizeVal").textContent = e.target.value + "px";
    }});
    document.getElementById("ttLead").addEventListener("input", e => {{
      const v = (e.target.value / 100).toFixed(2);
      ttEditor.style.lineHeight = v;
      document.getElementById("ttLeadVal").textContent = v;
    }});
    document.getElementById("ttTrack").addEventListener("input", e => {{
      const v = (e.target.value / 1000).toFixed(2) + "em";
      ttEditor.style.letterSpacing = v;
      document.getElementById("ttTrackVal").textContent = v;
    }});

    renderPlayground();
    }}

    // Clean standalone SVG downloader resolving current CSS theme colors
    function downloadSvg(svgId, filename) {{
      const el = document.getElementById(svgId);
      if (!el) return;
      const cs = getComputedStyle(document.body);
      const bg = cs.getPropertyValue("--card").trim() || "#FAF7F0";
      const ink = cs.getPropertyValue("--ink").trim() || "#1B1815";
      const grid = cs.getPropertyValue("--grid").trim() || "#B28432";
      const gridText = cs.getPropertyValue("--grid-text").trim() || "#8C6420";
      const hideGrid = document.body.classList.contains("hide-grid");
      const vb = el.getAttribute("viewBox").split(" ");
      const clone = el.cloneNode(true);
      clone.setAttribute("xmlns", "http://www.w3.org/2000/svg");
      clone.setAttribute("width", vb[2]);
      clone.setAttribute("height", vb[3]);
      if (hideGrid) {{
        clone.querySelectorAll(".phi-grid").forEach(n => n.remove());
      }}
      const style = document.createElementNS("http://www.w3.org/2000/svg", "style");
      style.textContent = `:root {{ --ink: ${{ink}}; --grid: ${{grid}}; --grid-text: ${{gridText}}; }}`;
      const rect = document.createElementNS("http://www.w3.org/2000/svg", "rect");
      rect.setAttribute("width", vb[2]);
      rect.setAttribute("height", vb[3]);
      rect.setAttribute("fill", bg);
      clone.insertBefore(rect, clone.firstChild);
      clone.insertBefore(style, clone.firstChild);
      const blob = new Blob([new XMLSerializer().serializeToString(clone)], {{ type: "image/svg+xml;charset=utf-8" }});
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = filename;
      a.click();
      setTimeout(() => URL.revokeObjectURL(url), 1000);
    }}

    // Live Phi Chancery font tester controls
    const FONT_SAMPLES = {{
      pushkin: "Я помню чудное мгновенье:\nпередо мной явилась ты,\nкак мимолётное виденье,\nкак гений чистой красоты.",
      pangram_ru: "Съешь же ещё этих мягких французских булок, да выпей чаю.\n1509 · 1522 · 2026 — φ = 1.618",
      pangram_en: "The quick brown fox jumps over the lazy dog.\nGolden proportions & optical harmony — № 1.618",
      kadoorie: "Kadoorie · Кадури · Золотое сечение φ\n«Искусство пропорций и живой каллиграфии»",
      alphabet: "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ\nабвгдеёжзийклмнопрстуфхцчшщъыьэюя\nABCDEFGHIJKLMNOPQRSTUVWXYZ\nabcdefghijklmnopqrstuvwxyz · 0123456789"
    }};
    function setFontSample(key) {{
      document.getElementById("ttEditor").value = FONT_SAMPLES[key] || "";
    }}
    const ttEditor = document.getElementById("ttEditor");
    document.getElementById("ttSize").addEventListener("input", e => {{
      ttEditor.style.fontSize = e.target.value + "px";
      document.getElementById("ttSizeVal").textContent = e.target.value + "px";
    }});
    document.getElementById("ttLead").addEventListener("input", e => {{
      const v = (e.target.value / 100).toFixed(2);
      ttEditor.style.lineHeight = v;
      document.getElementById("ttLeadVal").textContent = v;
    }});
    document.getElementById("ttTrack").addEventListener("input", e => {{
      const v = (e.target.value / 1000).toFixed(2) + "em";
      ttEditor.style.letterSpacing = v;
      document.getElementById("ttTrackVal").textContent = v;
    }});

    renderPlayground();
  </script>
</body>
</html>
'''


# ---------------------------------------------------------------------------
# Static Showcase Boards for Crisp README PNG Assets
# ---------------------------------------------------------------------------
def build_hero_board_html(bilingual: List[dict]) -> str:
    by_id = {v["id"]: v for v in bilingual}
    s4 = by_id["chancery"]
    s6 = by_id["swash-display"]
    return f'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"/><style>{SHARED_CSS}
body {{ padding: 28px 34px; }}
.banner {{ background: var(--surface); border: 1px solid var(--border); border-radius: 22px; padding: 28px 32px; }}
.b-head {{ display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 18px; border-bottom: 1px solid var(--border); padding-bottom: 14px; }}
.b-title {{ font-family: Georgia, serif; font-size: 28px; margin: 0; }}
.b-title span {{ color: var(--accent); }}
.b-meta {{ font-family: ui-monospace, Consolas, monospace; font-size: 12.5px; color: var(--muted); }}
.b-row {{ display: grid; grid-template-columns: 1.24fr 1fr; gap: 16px; margin-bottom: 14px; }}
.b-row:last-child {{ margin-bottom: 0; }}
.word-card {{ padding: 10px 14px 4px; }}
</style></head>
<body data-theme="obsidian">
  <div class="banner">
    <div class="b-head">
      <h1 class="b-title"><span>φ</span> Golden Ratio Calligraphy · Cyrillic &amp; Latin</h1>
      <div class="b-meta">φ = 1.6180 · 6 Styles · Analytical Minkowski Envelopes</div>
    </div>
    <div class="b-row">
      <div class="word-card"><span class="word-label">06 · Jewel Swash Display · Latin</span>{compose_bilingual_svg(s6, "Kadoorie")}</div>
      <div class="word-card"><span class="word-label">06 · Ювелирная антиква · Кириллица</span>{compose_bilingual_svg(s6, "Кадури")}</div>
    </div>
    <div class="b-row">
      <div class="word-card"><span class="word-label">04 · Chancery Italic · Latin</span>{compose_bilingual_svg(s4, "Kadoorie")}</div>
      <div class="word-card"><span class="word-label">04 · Канцеляреска · Кириллица</span>{compose_bilingual_svg(s4, "Кадури")}</div>
    </div>
  </div>
</body></html>'''


def build_bilingual_board_html(styles: List[dict], heading: str, lead: str) -> str:
    cards = "".join(f'''
      <article class="variant">
        <div class="variant-head">
          <div class="variant-title-group">
            <div class="variant-index">{v['num']}</div>
            <div>
              <h3>{html.escape(v['title'])} <span class="subtitle">— {html.escape(v['subtitle'])}</span></h3>
              <p class="tagline">{html.escape(v['desc'])}</p>
            </div>
          </div>
        </div>
        <div class="word-stack">
          <div class="word-card"><span class="word-label">Латиница · Kadoorie</span>{compose_bilingual_svg(v, "Kadoorie")}</div>
          <div class="word-card"><span class="word-label">Кириллица · Кадури</span>{compose_bilingual_svg(v, "Кадури")}</div>
        </div>
      </article>''' for v in styles)
    return f'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"/><style>{SHARED_CSS}
body {{ padding: 28px 30px; }}
.board-h {{ margin: 0 0 6px; font-family: Georgia, serif; font-weight: 400; font-size: 32px; }}
.board-p {{ margin: 0 0 22px; color: var(--muted); font-size: 14.5px; }}
</style></head>
<body data-theme="parchment">
  <h1 class="board-h">{html.escape(heading)}</h1>
  <p class="board-p">{html.escape(lead)}</p>
  {cards}
</body></html>'''


def build_capitals_board_html(capitals: List[dict]) -> str:
    cards = []
    for v in capitals:
        glyphs_html = "".join(
            f'<div class="glyph-card"><div class="glyph-label"><span>{ch}</span><span>φ-сетка</span></div>{render_capital_svg(v, ch, standalone=False, include_grid=True)}</div>'
            for ch in ("А", "О", "Д", "Я")
        )
        cards.append(f'''
        <article class="variant">
          <div class="variant-head">
            <div class="variant-title-group">
              <div class="variant-index">{v['num']}</div>
              <div>
                <h3>{html.escape(v['title'])} <span class="subtitle">— {html.escape(v['subtitle'])}</span></h3>
                <p class="tagline">{html.escape(v['tagline'])}</p>
              </div>
            </div>
          </div>
          <div class="glyph-grid">{glyphs_html}</div>
          <div class="cap-words">
            <div class="word-card"><span class="word-label">Превью · ОДА</span>{render_capital_word_svg(v, "ОДА")}</div>
            <div class="word-card"><span class="word-label">Превью · ЯД</span>{render_capital_word_svg(v, "ЯД")}</div>
          </div>
        </article>''')
    return f'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"/><style>{SHARED_CSS}
body {{ padding: 28px 30px; }}
.board-h {{ margin: 0 0 6px; font-family: Georgia, serif; font-weight: 400; font-size: 32px; }}
.board-p {{ margin: 0 0 22px; color: var(--muted); font-size: 14.5px; }}
</style></head>
<body data-theme="parchment">
  <h1 class="board-h">Кириллица · Прописные А, О, Д, Я (01–03)</h1>
  <p class="board-p">Полосы φ⁻² : φ⁻³ : φ⁻², перекладина А и низ овала Я на H/φ², свес О = H/φ⁸ (2.13%), спуск ножек Д = −H/φ⁴.</p>
  {"".join(cards)}
</body></html>'''


def export_all(root: Path, write_boards: bool = False) -> dict:
    """Build all SVGs, interactive GitHub Pages studio, and optional screenshot boards."""
    from .styles_bilingual import build_all_bilingual
    from .styles_capitals import build_all_capitals

    capitals = build_all_capitals()
    bilingual = build_all_bilingual()

    # 1. Export capital SVGs (01–03)
    cap_name = {"А": "A", "О": "O", "Д": "D", "Я": "YA"}
    svg_count = 0
    for v in capitals:
        vdir = root / "svgs" / "capitals" / v["id"]
        vdir.mkdir(parents=True, exist_ok=True)
        for ch in ("А", "О", "Д", "Я"):
            (vdir / f"{cap_name[ch]}_grid.svg").write_text(render_capital_svg(v, ch, standalone=True, include_grid=True), encoding="utf-8")
            (vdir / f"{cap_name[ch]}_clean.svg").write_text(render_capital_svg(v, ch, standalone=True, include_grid=False), encoding="utf-8")
            svg_count += 2
        (vdir / "word_ODA.svg").write_text(render_capital_word_svg(v, "ОДА", standalone=True), encoding="utf-8")
        (vdir / "word_YAD.svg").write_text(render_capital_word_svg(v, "ЯД", standalone=True), encoding="utf-8")
        svg_count += 2

    # 2. Export bilingual wordmark SVGs (01–06)
    wm_dir = root / "svgs" / "wordmarks"
    wm_dir.mkdir(parents=True, exist_ok=True)
    for v in bilingual:
        prefix = f"{v['num']}_{v['id']}"
        (wm_dir / f"{prefix}_Kadoorie_clean.svg").write_text(compose_bilingual_svg(v, "Kadoorie", standalone=True, include_grid=False), encoding="utf-8")
        (wm_dir / f"{prefix}_Kadoorie_grid.svg").write_text(compose_bilingual_svg(v, "Kadoorie", standalone=True, include_grid=True), encoding="utf-8")
        (wm_dir / f"{prefix}_Kaduri_clean.svg").write_text(compose_bilingual_svg(v, "Кадури", standalone=True, include_grid=False), encoding="utf-8")
        (wm_dir / f"{prefix}_Kaduri_grid.svg").write_text(compose_bilingual_svg(v, "Кадури", standalone=True, include_grid=True), encoding="utf-8")
        svg_count += 4

    # 3. Export unified interactive GitHub Pages Studio
    docs_dir = root / "docs"
    docs_dir.mkdir(parents=True, exist_ok=True)
    studio_path = docs_dir / "index.html"
    studio_path.write_text(build_studio_html(capitals, bilingual), encoding="utf-8")

    # 4. Optional temporary screenshot boards for PNG rendering
    boards = {}
    if write_boards:
        bdir = root / "_boards"
        bdir.mkdir(parents=True, exist_ok=True)
        boards["hero"] = bdir / "hero.html"
        boards["hero"].write_text(build_hero_board_html(bilingual), encoding="utf-8")
        boards["capitals"] = bdir / "capitals.html"
        boards["capitals"].write_text(build_capitals_board_html(capitals), encoding="utf-8")
        boards["bilingual_01_03"] = bdir / "bilingual_01_03.html"
        boards["bilingual_01_03"].write_text(
            build_bilingual_board_html(
                bilingual[:3],
                "Билингва φ · Базовые инструменты (01–03)",
                "Ширококонечное перо, остроконечный копперплейт и широкая кисть в прогрессии x-height = H/φ, descender = −H/φ³.",
            ),
            encoding="utf-8",
        )
        boards["bilingual_04_06"] = bdir / "bilingual_04_06.html"
        boards["bilingual_04_06"].write_text(
            build_bilingual_board_html(
                bilingual[3:],
                "Билингва φ · Утончённые каллиграфические (04–06)",
                "Канцеляреска (Арриги/Цапф), воздушный слитный Спенсериан и ювелирная антиква с росчерками K/К.",
            ),
            encoding="utf-8",
        )

    return {
        "svg_count": svg_count,
        "studio_path": studio_path,
        "boards": boards,
    }
