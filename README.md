# φ · Golden Ratio Calligraphy — Cyrillic & Latin Type Lab

<p align="center">
  <img src="assets/hero_banner.png" alt="Golden Ratio Calligraphy — Kadoorie / Кадури" width="100%"/>
</p>

<p align="center">
  <a href="https://amii609.github.io/golden-cyrillic/"><strong>Live Interactive Type Studio</strong></a> ·
  <a href="docs/MATHEMATICS.md"><strong>Mathematical Monograph</strong></a> ·
  <a href="#gallery"><strong>Specimen Gallery</strong></a> ·
  <a href="#quick-start"><strong>Quick Start</strong></a>
</p>

A parametric calligraphy & type-design laboratory exploring **Cyrillic and Latin letterforms** governed by the **Golden Ratio** ($\varphi = \frac{1+\sqrt{5}}{2} \approx 1.6180339887$).

Instead of overlaying decorative spirals on top of arbitrary drawings, every structural proportion—vertical metric bands, lowercase progression, optical overshoot, broad-nib angles, italic slants, and stroke contrast ladders—is derived analytically from powers of $\varphi$, then rendered through **exact differential-geometry Minkowski broad-nib envelopes** and arc-length parameterized pressure curves in pure **Python + NumPy**.

> **О проекте (RU):** Исследовательская лаборатория параметрической каллиграфии для **кириллицы и латиницы** на законах золотого сечения ($\varphi \approx 1.618$). Шесть каллиграфических систем — от гуманистического широкого пера и канцелярески до слитного Спенсериана и ювелирной антиквы с росчерками — плюс интерактивная веб-песочница с экспортом векторных SVG.

---

## Live Interactive Studio

Open [`docs/index.html`](docs/index.html) locally or visit **[amii609.github.io/golden-cyrillic](https://amii609.github.io/golden-cyrillic/)**:

- **Live Word Composer** — switch between all 6 styles, type custom bilingual words, or test presets (`Kadoorie`, `Кадури`, `adore`, `radio`, `idea`, `орда`, `удар`, `ода`, `род`, `дар`) and **download standalone SVGs** in one click.
- **Toggleable $\varphi$-Construction Grid** — inspect exact metric cuts, Kepler boxes, golden spirals, and nib-angle indicators, or hide the grid to judge pure optical rhythm.
- **Three Editorial Themes** — *Parchment*, *Obsidian*, and *Architectural Blueprint*.

---

## Mathematical Architecture ($\varphi$-System)

All numerical details and derivations are documented in [**`docs/MATHEMATICS.md`**](docs/MATHEMATICS.md).

| Typographic Property | Formula | Value | Role in the System |
| :--- | :--- | :--- | :--- |
| **Golden Ratio** | $\varphi = (1+\sqrt{5})/2$ | `1.61803` | Fundamental scaling constant |
| **Capital Vertical Bands** | $\varphi^{-2} : \varphi^{-3} : \varphi^{-2}$ | `0.382 : 0.236 : 0.382` | Exact sum `1.000`; aligns **А** crossbar & **Я** bowl base |
| **Lowercase Progression (01–03)** | $\varphi^{-1} : \varphi^{-2} : \varphi^{-3}$ | `0.618 : 0.382 : 0.236` | x-height : ascender headroom : descender depth |
| **Chancery Progression (04–05)** | $\varphi^{-1.5} : \varphi^{-2.5}$ | `0.486 : 0.300` | Tall Renaissance ascenders; $\text{x-height}/\text{descender} = \varphi$ |
| **Optical Overshoot** | $1 / \varphi^{8}$ | `2.13%` | Canonical round-glyph overshoot (**О, о, a, d, e, р**) |
| **Lowercase Stem Weight** | $\varphi^{-0.25}$ | `0.887` | Optical weight balance relative to capitals |
| **Broad-Nib Angles** | $\arctan(1/\varphi),\; \arctan(1/\sqrt{\varphi})$ | `31.72°` / `38.17°` | Golden rectangle diagonal (01) & Kepler angle (04) |
| **Italic Slants** | $\arctan(\varphi^{-2}),\; \arctan(\varphi^{-3}),\; \arctan(\varphi^{-4})$ | `20.9°` / `13.3°` / `8.3°` | Spencerian (05), Copperplate (02), Chancery & Brush (04, 03) |
| **Contrast Ladder** | $\varphi^{2} \to \varphi^{4.5}$ | `2.62:1` → `8.71:1` | Brush (`φ²`), Broad-Nib (`φ³`), Chancery (`φ³·⁵`), Display (`φ⁴`), Spencerian (`φ⁴·⁵`) |
| **Cyrillic Д Architecture** | Roof $= W/\varphi$, Legs $= -H/\varphi^{4}$ | `0.618·W`, `−0.146·H` | Golden top proportion and classic hanging feet |

### Analytical Minkowski Broad-Nib Envelope

Rather than stamping overlapping circles along a spline, broad-nib strokes (Styles **01** and **04**) compute the **exact differential-geometry envelope** of a rotated elliptical nib $M = R(\alpha)\,\mathrm{diag}(a^2, b^2)\,R(\alpha)^T$ sweeping a cubic Bézier curve with unit normal $\hat{\mathbf{N}}(t)$:

$$\mathbf{o}(\hat{\mathbf{N}}) = \frac{M\,\hat{\mathbf{N}}}{\sqrt{\hat{\mathbf{N}}^T M\,\hat{\mathbf{N}}}}$$

This yields razor-sharp flat-pen contrast transitions, smooth diagonal stress on curved ovals, and crisp chiseled end caps at arbitrary zoom levels.

---

## Gallery

### Refined Calligraphic Systems (04–06) · `Kadoorie` / `Кадури`
- **04 · Chancery Italic (*Канцеляреска*)** — Renaissance Arrighi/Zapf spirit, `38.2°` nib, `8.3°` slant, almond counters, tall flagged ascenders (`x-height = H/φ¹·⁵`).
- **05 · Delicate Spencerian (*Воздушный Спенсериан*)** — `4.2 px` hairlines, `8.71:1` (`φ⁴·⁵`) contrast, `20.9°` slant, looped ascenders/descenders, continuous ligature joins.
- **06 · Jewel Swash Display (*Ювелирная антиква*)** — Upright `0°`, `6.85:1` (`φ⁴`) contrast, Optima-inspired flared waists, teardrop terminals, sweeping **K / К** swash leg.

<p align="center">
  <img src="assets/preview_bilingual_04_06.png" alt="Refined Bilingual Calligraphic Styles 04-06" width="100%"/>
</p>

### Foundational Tool Systems (01–03) · `Kadoorie` / `Кадури`
- **01 · Humanist Broad-Nib** (`31.7°`, `φ³`) — double-story humanist `a`, architectural upright Cyrillic `д`.
- **02 · Pointed Pen Copperplate** (`13.3°`, `φ⁴`) — calligraphic single-story `a/а`, cursive looped `д` & `у`.
- **03 · Expressive Neo-Brush** (`8.3°`, `φ²`) — kinetic open ovals and lifted-bristle tapered exits.

<p align="center">
  <img src="assets/preview_bilingual_01_03.png" alt="Foundational Bilingual Calligraphic Styles 01-03" width="100%"/>
</p>

### Cyrillic Capital DNA (01–03) · `А, О, Д, Я` + `ОДА` / `ЯД`

<p align="center">
  <img src="assets/preview_cyrillic_dna.png" alt="Cyrillic Capitals A O D YA in Styles 01-03" width="100%"/>
</p>

---

## Quick Start

Requires **Python 3.10+** and **NumPy** (no heavy graphics or font compilation dependencies required to generate vectors and the web studio).

```bash
git clone https://github.com/AmII609/golden-cyrillic.git
cd golden-cyrillic
pip install -e .
```

Regenerate all **54 standalone SVGs** and the interactive studio (`docs/index.html`):

```bash
python -m golden_cyrillic
```

Run the mathematical and geometry verification suite:

```bash
python -m unittest discover -s tests -v
```

---

## Project Structure

```text
golden-cyrillic/
├── src/golden_cyrillic/
│   ├── math_phi.py          # Exact φ constants, golden metric progressions, Bézier & spiral math
│   ├── strokes.py           # Minkowski broad-nib envelope & variable-width pressure engines
│   ├── styles_capitals.py   # Cyrillic capital DNA (А, О, Д, Я) across styles 01–03
│   ├── styles_bilingual.py  # Bilingual Latin + Cyrillic systems across all 6 styles (01–06)
│   ├── renderer.py          # Standalone SVG exporter & unified interactive HTML studio builder
│   └── cli.py               # CLI entry point (`golden-cyrillic`)
├── docs/
│   ├── index.html           # Unified Interactive Type Studio (GitHub Pages root)
│   └── MATHEMATICS.md       # Full mathematical derivations & optical compensation notes
├── svgs/
│   ├── capitals/            # Clean & φ-grid SVGs for А, О, Д, Я + ОДА, ЯД
│   └── wordmarks/           # Clean & φ-grid SVGs for Kadoorie & Кадури (styles 01–06)
├── assets/                  # High-resolution PNG previews for README
└── tests/
    └── test_geometry.py     # Unit tests for φ identities, stroke envelopes, and SVG generation
```

---

## Roadmap

- [ ] Expand the selected master direction (**04 Chancery Italic** or **06 Jewel Swash Display**) to the full 33-letter Russian Cyrillic + 26-letter Latin alphabet (upper + lower, numerals, punctuation).
- [ ] Add OpenType `swsh` (swash alternates) and `liga` (calligraphic ligatures) definitions.
- [ ] Export compiled `.otf` / `.ttf` / `.woff2` binaries via `fontTools` after optical hinting and kerning-pair refinement.

## License

Released under the [MIT License](LICENSE).
