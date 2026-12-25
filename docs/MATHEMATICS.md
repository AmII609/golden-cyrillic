# Mathematical Monograph — Golden Ratio Calligraphy ($\varphi$)

This document explains the mathematical framework behind **Golden Ratio Calligraphy** (`golden-cyrillic`), including the exact geometric identities governing proportions, the differential-geometry derivation of the broad-nib stroke engine, and where strict mathematics intentionally yields to human optical perception.

---

## 1. Fundamental Constant & Powers of $\varphi$

The Golden Ratio is the positive root of $\varphi^2 - \varphi - 1 = 0$:

$$\varphi = \frac{1 + \sqrt{5}}{2} \approx 1.618033988749895$$

Its reciprocal powers satisfy $\varphi^{-n} = \varphi^{-(n+1)} + \varphi^{-(n+2)}$, creating self-similar subdivisions without arbitrary constants:

| Power | Exact Expression | Decimal | Typographic Role |
| :--- | :--- | :---: | :--- |
| $\varphi^0$ | $1$ | `1.0000` | Capital height (`CAP = 460` units) |
| $\varphi^{-1/4}$ | $\varphi^{-0.25}$ | `0.8867` | Lowercase-to-uppercase stem weight ratio |
| $\varphi^{-1/2}$ | $1/\sqrt{\varphi}$ | `0.7862` | Kepler harmonic glyph width (`W_CLASSIC`) |
| $\varphi^{-1}$ | $\varphi - 1$ | `0.6180` | Standard `x-height`, `Д` roof width ($W/\varphi$) |
| $\varphi^{-1.25}$ | $\varphi^{-5/4}$ | `0.5480` | Editorial Display `x-height` (Style 06) |
| $\varphi^{-1.5}$ | $\varphi^{-3/2}$ | `0.4859` | Aristocratic Chancery/Spencerian `x-height` (Styles 04–05) |
| $\varphi^{-2}$ | $2 - \varphi$ | `0.3820` | Shared axis for **А** crossbar and **Я** bowl floor; ascender room |
| $\varphi^{-2.5}$ | $\varphi^{-5/2}$ | `0.3003` | Chancery/Spencerian descender depth ($\text{x-height}/\text{desc} = \varphi$) |
| $\varphi^{-3}$ | $2\varphi - 3$ | `0.2361` | Standard descender depth (Styles 01–03); middle vertical capital band |
| $\varphi^{-4}$ | $5 - 3\varphi$ | `0.1459` | Hanging legs of capital **Д** below baseline |
| $\varphi^{-8}$ | $34 - 21\varphi$ | `0.0213` | Optical overshoot (`2.13%`) for curved bowls and ovals |

---

## 2. Vertical Metric Identities

### 2.1 Symmetric Three-Band Capital Subdivision
Placing two golden cuts inside `[0, CAP]`—at $\varphi^{-1}$ and $\varphi^{-2}$ from the baseline—partitions the capital height into three self-similar bands:

$$\varphi^{-2} + \varphi^{-3} + \varphi^{-2} = 0.381966 + 0.236068 + 0.381966 = 1.000000$$

Because the lower cut sits at $H / \varphi^2 \approx 0.382 H$ above the baseline, both the crossbar of **А** and the bottom waist of Cyrillic **Я** naturally share the exact same harmonic horizon.

### 2.2 Lowercase Geometric Progressions
- **Foundational styles (01–03):**
  $$\text{x-height} : \text{ascender headroom} : \text{descender} = \varphi^{-1} : \varphi^{-2} : \varphi^{-3}$$
  Every successive vertical zone shrinks by exactly $\varphi$.
- **Aristocratic Chancery & Spencerian (04–05):**
  Classical Renaissance italics (*Arrighi*, *Zapf Chancery*) gain elegance from compact lowercase bodies and lofty ascenders/descenders. Shifting the exponent by $0.5$ preserves the golden ratio between body and descender:
  $$\frac{\text{x-height}}{\text{descender}} = \frac{\varphi^{-1.5}}{\varphi^{-2.5}} = \varphi$$

---

## 3. Golden & Kepler Pen Angles

Instead of picking arbitrary degrees, every tool angle is an arctangent of a power of $\varphi$:

1. **Broad-Nib Angle (Style 01):**
   $$\alpha_{\text{broad}} = \arctan\!\left(\frac{1}{\varphi}\right) \approx 31.72^\circ$$
   Geometrically, this is the exact diagonal inclination of a Golden Rectangle ($1 : \varphi$). It lands directly inside the historical $30^\circ\text{–}35^\circ$ humanist broad-nib sweet spot.

2. **Chancery Italic Nib Angle (Style 04):**
   $$\alpha_{\text{chancery}} = \arctan\!\left(\frac{1}{\sqrt{\varphi}}\right) \approx 38.17^\circ$$
   This is the acute angle of a **Kepler triangle** (sides $1 : \sqrt{\varphi} : \varphi$), producing the crisper, slightly steeper stress characteristic of 16th-century *Cancellaresca*.

3. **Italic Slant Progression:**
   - **Style 05 (Spencerian):** $\arctan(\varphi^{-2}) \approx 20.91^\circ$
   - **Style 02 (Copperplate):** $\arctan(\varphi^{-3}) \approx 13.28^\circ$
   - **Styles 03 & 04 (Brush / Chancery):** $\arctan(\varphi^{-4}) \approx 8.30^\circ$

---

## 4. Analytical Minkowski Broad-Nib Envelope

In `src/golden_cyrillic/strokes.py`, broad-nib strokes are **not** approximated by stamping circles along a path. Instead, we compute the exact envelope (Minkowski sum) of a cubic Bézier spine $\mathbf{P}(t)$ swept by a rotated elliptical nib with semi-axes $a = w_{\text{nib}}/2$ (broad edge) and $b = h_{\text{nib}}/2$ (thin edge, where $a/b = \varphi^3$ or $\varphi^{3.5}$).

Let $R(\alpha)$ be the 2D rotation matrix aligning the $x$-axis with the nib angle $\alpha$, and define the symmetric positive-definite shape matrix:

$$M = R(\alpha)\,\begin{pmatrix} a^2 & 0 \\ 0 & b^2 \end{pmatrix}\,R(\alpha)^T$$

For any point $\mathbf{P}(t)$ with unit curve normal $\hat{\mathbf{N}}(t) = (-T_y, T_x)$, the support function of the ellipse in direction $\hat{\mathbf{N}}$ is $h(\hat{\mathbf{N}}) = \sqrt{\hat{\mathbf{N}}^T M \hat{\mathbf{N}}}$, and the **exact boundary contact point** relative to the spine is its gradient:

$$\mathbf{o}(\hat{\mathbf{N}}) = \nabla h(\hat{\mathbf{N}}) = \frac{M\,\hat{\mathbf{N}}}{\sqrt{\hat{\mathbf{N}}^T M\,\hat{\mathbf{N}}}}$$

Therefore the outer and inner calligraphic contours are:

$$\mathbf{C}_{\text{left}}(t) = \mathbf{P}(t) + \mathbf{o}(\hat{\mathbf{N}}(t)), \qquad \mathbf{C}_{\text{right}}(t) = \mathbf{P}(t) - \mathbf{o}(\hat{\mathbf{N}}(t))$$

Closed ovals (`broad_nib_oval`) emit $\mathbf{C}_{\text{left}}$ forward and $\mathbf{C}_{\text{right}}$ reversed so both `evenodd` and `nonzero` SVG fill rules render a clean hollow counter. Open strokes close seamlessly with exact elliptical nib-chisel caps.

---

## 5. Arc-Length Parameterized Pressure Envelopes

For flexible tools (Styles **02 Copperplate**, **03 Neo-Brush**, **05 Spencerian**, and **06 Swash Display**), naive Bézier parameter $t \in [0, 1]$ travels at non-uniform speed, which distorts pressure swells near tight bends. We therefore reparameterize every multi-segment spline by normalized cumulative arc length $u(s) \in [0, 1]$:

- **Pointed Pen & Spencerian (`smooth_swell`):** asymmetric raised-sine pressure peaking near the stroke's optical center of gravity with contrast ratios $\varphi^4 \approx 6.85:1$ and $\varphi^{4.5} \approx 8.71:1$.
- **Neo-Brush (`brush_taper`):** rapid bristle bloom, brief body sustain ($\varphi^2 \approx 2.62:1$), and sharp lifted-tip taper.
- **Swash Display (`flared_stem`):** Optima-inspired vertical waist modulation $w(u) = w_0(1 - \gamma\sin(\pi u))$ that eliminates mechanical rigidity in upright stems.

---

## 6. Logarithmic Golden Spiral

Construction overlays for curved counters (**О**, **Я**) use the exact logarithmic golden spiral whose radius multiplies by $\varphi$ every quarter-turn ($\pi/2$ radians):

$$r(\theta) = r_0 \cdot \varphi^{\frac{2\theta}{\pi}} = r_0 \exp\!\left(\frac{2\ln\varphi}{\pi}\,\theta\right)$$

---

## 7. Where Mathematics Ends and Optical Design Begins

A core takeaway of this study is that **pure geometry alone does not produce good typography**:

1. **Overshoot ($1/\varphi^8 \approx 2.13\%$):** A mathematically exact circle between `Baseline` and `Cap` looks shorter than a flat stem. Extending round extrema by $1/\varphi^8$ restores visual alignment.
2. **Lowercase Lightening ($\varphi^{-0.25} \approx 0.887$):** Using identical stem widths for capitals and lowercase makes lowercase text appear congested and heavy.
3. **Counter Balance & Kerning:** Cyrillic letters such as **Д**, **Я**, **д**, **у**, **и** carry asymmetric visual mass that must be balanced optically with per-pair kerning rather than uniform bounding boxes.
4. **Script-Specific Anatomy:** Rather than forcing Latin geometry onto Cyrillic, broad-nib styles pair double-story Latin `a` with single-story Chancery `а` and architectural upright `д`, while cursive pointed-pen styles honor the handwritten Russian loop forms of `д` and `у`.

---

## 8. OpenType Compilation Pipeline (`Phi Chancery Regular`, 1000 UPM)

To turn parametric stroke geometry into an installable desktop and web font (`fonts/PhiChancery-Regular.{otf,ttf,woff2}`, 149 glyphs), `src/golden_cyrillic/font_compiler.py` executes a four-stage computational pipeline:

1. **Native Y-Up Minkowski Extraction:** Every glyph stroke is sampled in 1000 UPM coordinates (`CAP = 700`, `x-height = 340`, `descender = −210`) with Noordzij subtle expansion (`quill_scale`), Horizontal-Vertical thinning (`HV_COMP = 0.88`), and acute-junction thinning (`14–22%`).
2. **Exact 2D Boolean Contour Union:** Overlapping calligraphic strokes are merged via `skia-pathops` (`pathops.simplify`), eliminating internal overlap intersections and enforcing strict PostScript (CCW outer / CW inner) and TrueType (CW outer / CCW inner) winding rules.
3. **Curvature-Preserving Cubic & Quadratic Fitting:** Corners exceeding a `34°` turning threshold are preserved as crisp chiseled vertices; smooth arcs are simplified via Ramer–Douglas–Peucker and fitted with smooth Catmull–Rom cubic Bézier handles (for CFF `.otf`), then converted to quadratic TrueType splines via `Cu2Qu` (`max_err = 1.0` unit) for `.ttf` and Brotli-compressed `.woff2`.
4. **Metric & Kerning Synthesis:** Bounding-box left sidebearings, `OS/2` typographic metrics, and 110+ bilingual Cyrillic/Latin kerning pairs are written into standard OpenType tables (`head`, `hhea`, `OS/2`, `name`, `cmap`, `hmtx`, `post`, `kern`).

