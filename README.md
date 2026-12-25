# φ · Golden Ratio Calligraphy — Phi Chancery & Type Lab

<p align="center">
  <img src="assets/hero_banner.png" alt="Golden Ratio Calligraphy — Kadoorie / Кадури" width="100%"/>
</p>

<p align="center">
  <a href="https://amii609.github.io/golden-cyrillic/"><strong>Live Interactive Studio &amp; Type Tester</strong></a> ·
  <a href="fonts/PhiChancery-Regular.otf"><strong>Download .OTF</strong></a> ·
  <a href="fonts/PhiChancery-Regular.ttf"><strong>Download .TTF</strong></a> ·
  <a href="docs/RESEARCH.md"><strong>Scientific Bibliography</strong></a> ·
  <a href="docs/MATHEMATICS.md"><strong>Mathematical Monograph</strong></a>
</p>

A parametric calligraphy & type-design project combining **Golden Ratio ($\varphi \approx 1.618$) geometry**, **peer-reviewed typography & reading-psychophysics research**, and **analytical Minkowski broad-nib envelopes**—culminating in a **complete, installable bilingual Cyrillic + Latin typeface (`Phi Chancery Regular`, 149 glyphs)** alongside a 6-style parametric calligraphy lab.

> **О проекте (RU):** Полноценный устанавливаемый каллиграфический шрифт **`Phi Chancery Regular`** (**149 глифов**: вся русская кириллица `А–Я, а–я, Ёё`, латиница `A–Z, a–z`, цифры `0–9`, пунктуация и кернинг) + исследовательская лаборатория из 6 каллиграфических стилей на законах золотого сечения (`φ ≈ 1.618`) с опорой на научные работы по типографике и психофизике чтения.

---

## Installable Font Release: `Phi Chancery Regular` (v2.0)

Compiled from native 1000 UPM analytical Minkowski broad-nib outlines, merged via exact 2D Boolean union (`skia-pathops`) with curvature-preserving cubic & quadratic Bézier fitting (`fontTools` + `Cu2Qu`) and bilingual OpenType kerning:

- **Desktop OpenType (CFF):** [`fonts/PhiChancery-Regular.otf`](fonts/PhiChancery-Regular.otf)
- **Desktop TrueType:** [`fonts/PhiChancery-Regular.ttf`](fonts/PhiChancery-Regular.ttf)
- **Web Font (Brotli WOFF2, ~24 KB):** [`fonts/PhiChancery-Regular.woff2`](fonts/PhiChancery-Regular.woff2)
- **Try it live in the browser:** **[amii609.github.io/golden-cyrillic/#font-live](https://amii609.github.io/golden-cyrillic/#font-live)**

<p align="center">
  <img src="assets/specimen_phi_chancery.png" alt="Phi Chancery Regular — Full 149-glyph Cyrillic & Latin Specimen" width="100%"/>
</p>

---

## Scientific & Typographic Foundations

Rather than treating $\varphi$ as mysticism, this typeface operationalizes findings from computational typography, calligraphic stroke theory, and vision science (full bibliography in [**`docs/RESEARCH.md`**](docs/RESEARCH.md) and derivations in [**`docs/MATHEMATICS.md`**](docs/MATHEMATICS.md)):

| Principle / Research | Reference | Implemented in Code |
| :--- | :--- | :--- |
| **Parametric Meta-Typography** | Knuth (*Mathematical Typography*, 1979) | Skeleton geometry separated from nib/pressure engines |
| **Exact Broad-Nib Envelopes** | Hobby (*Digitized Brush Trajectories*, 1985) | Analytical Minkowski sum $M = R(\alpha)\,\mathrm{diag}(a^2,b^2)\,R(\alpha)^T$ |
| **Fair Calligraphic Curves** | Levien (*From Spiral to Spline*, 2009) | $G^2$-smooth cubics + arc-length reparameterization + Boolean union |
| **Translation + Expansion** | Noordzij (*The Stroke*, 1985/2005) | Kepler nib `38.17°` (`atan(1/√φ)`) + subtle elastic quill bloom (`quill_scale`) |
| **Legibility & Contrast Band** | Beier (*Reading Letters*, 2012; 2021) · Legge & Bigelow (2011) | Contrast calibrated to $\varphi^{3.1} \approx 4.44:1$; generous ascenders `H/φ¹·⁵` |
| **Optical Illusions** | Vision science psychophysics | Round overshoot $1/\varphi^8$ (`2.13%`), horizontal thinning `HV_COMP = 0.88`, acute-junction thinning (`14–22%`) |
| **Unitized Horizontal Rhythm** | Blokland (*Leiden PhD*, 2016) | Sidebearings tied to `n`-counter golden module + 120+ bilingual kerning pairs |
| **Authentic Cyrillic Forms** | Korolkova (*Живая типографика*) · Gordon (*Книга про буквы*) | True Russian Chancery anatomy (`б, д, ж, и, л, п, т, у, ф, ц, щ, я`) — not tilted Latin |

---

## Mathematical Architecture ($\varphi$-System)

| Typographic Property | Formula | Value | Role in the System |
| :--- | :--- | :--- | :--- |
| **Golden Ratio** | $\varphi = (1+\sqrt{5})/2$ | `1.61803` | Fundamental scaling constant |
| **Capital Vertical Bands** | $\varphi^{-2} : \varphi^{-3} : \varphi^{-2}$ | `0.382 : 0.236 : 0.382` | Exact sum `1.000`; aligns **А** crossbar & **Я** bowl floor |
| **Chancery Lowercase Ratio** | $\varphi^{-1.5} : \varphi^{-2.5}$ | `0.486 : 0.300` | Tall Renaissance ascenders; $\text{x-height}/\text{descender} = \varphi$ |
| **Optical Overshoot** | $1 / \varphi^{8}$ | `2.13%` | Canonical round-glyph overshoot (**О, о, a, d, e, р**) |
| **Lowercase Stem Weight** | $\varphi^{-0.25}$ | `0.887` | Optical weight balance relative to capitals |
| **Broad-Nib Angles** | $\arctan(1/\varphi),\; \arctan(1/\sqrt{\varphi})$ | `31.72°` / `38.17°` | Golden rectangle diagonal (01) & Kepler angle (04 / Phi Chancery) |
| **Italic Slants** | $\arctan(\varphi^{-2}),\; \arctan(\varphi^{-3}),\; \arctan(\varphi^{-4})$ | `20.9°` / `13.3°` / `8.3°` | Spencerian (05), Copperplate (02), Chancery & Brush (04, 03) |
| **Contrast Ladder** | $\varphi^{2} \to \varphi^{4.5}$ | `2.62:1` → `8.71:1` | Brush (`φ²`), Phi Chancery (`φ³·¹`), Display (`φ⁴`), Spencerian (`φ⁴·⁵`) |

### Analytical Minkowski Broad-Nib Envelope

$$\mathbf{o}(\hat{\mathbf{N}}) = \frac{M\,\hat{\mathbf{N}}}{\sqrt{\hat{\mathbf{N}}^T M\,\hat{\mathbf{N}}}}, \qquad M = R(\alpha)\,\begin{pmatrix} a^2 & 0 \\ 0 & b^2 \end{pmatrix}\,R(\alpha)^T$$

---

## Six-Style Parametric Lab Gallery

### Refined Calligraphic Systems (04–06) · `Kadoorie` / `Кадури`
<p align="center">
  <img src="assets/preview_bilingual_04_06.png" alt="Refined Bilingual Calligraphic Styles 04-06" width="100%"/>
</p>

### Foundational Tool Systems (01–03) · `Kadoorie` / `Кадури`
<p align="center">
  <img src="assets/preview_bilingual_01_03.png" alt="Foundational Bilingual Calligraphic Styles 01-03" width="100%"/>
</p>

### Cyrillic Capital DNA (01–03) · `А, О, Д, Я` + `ОДА` / `ЯД`
<p align="center">
  <img src="assets/preview_cyrillic_dna.png" alt="Cyrillic Capitals A O D YA in Styles 01-03" width="100%"/>
</p>

---

## Quick Start

Requires **Python 3.10+**.

```bash
git clone https://github.com/AmII609/golden-cyrillic.git
cd golden-cyrillic
pip install -e .
```

Rebuild all **54 SVGs**, the **interactive GitHub Pages studio** (`docs/index.html`), and the **compiled fonts** (`PhiChancery-Regular.{otf,ttf,woff2}`):

```bash
python -m golden_cyrillic
```

Run the mathematical, geometry, and OpenType font verification suite:

```bash
python -m unittest discover -s tests -v
```

---

## Project Structure

```text
golden-cyrillic/
├── fonts/
│   ├── PhiChancery-Regular.otf      # Installable OpenType (CFF cubic curves, 149 glyphs)
│   ├── PhiChancery-Regular.ttf      # Installable TrueType (quadratic curves via Cu2Qu)
│   └── PhiChancery-Regular.woff2    # Brotli-compressed web font (~24 KB)
├── src/golden_cyrillic/
│   ├── math_phi.py                  # Exact φ constants, golden progressions, Bézier & spiral math
│   ├── strokes.py                   # Minkowski broad-nib envelope, quill expansion, HV compensation
│   ├── phi_chancery_glyphs.py       # Full 149-glyph bilingual Phi Chancery master + kerning table
│   ├── font_compiler.py             # skia-pathops Boolean union + fontTools OTF/TTF/WOFF2 builder
│   ├── styles_capitals.py           # Cyrillic capital DNA (А, О, Д, Я) across styles 01–03
│   ├── styles_bilingual.py          # 6-style bilingual comparison lab (01–06)
│   ├── renderer.py                  # Standalone SVGs + unified interactive studio HTML
│   └── cli.py                       # CLI entry point (`golden-cyrillic`)
├── docs/
│   ├── index.html                   # Live Interactive Studio & Phi Chancery Type Tester (GitHub Pages)
│   ├── fonts/                       # Web-served font binaries for GitHub Pages
│   ├── MATHEMATICS.md               # Mathematical derivations & Minkowski envelope proof
│   └── RESEARCH.md                  # Annotated scientific & typographic bibliography
├── svgs/                            # 54 standalone clean & φ-grid vector SVGs
├── assets/                          # High-resolution PNG specimens for README
└── tests/
    └── test_geometry.py             # Unit tests for φ math, SVGs, and compiled font integrity
```

## License

Released under the [MIT License](LICENSE).
