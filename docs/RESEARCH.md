# Scientific & Typographic Foundations

This project sits at the intersection of **computational geometry**, **calligraphic stroke theory**, **reading psychophysics**, and **Cyrillic/Latin type history**. Below is the curated bibliography of academic works and master treatises that directly shaped the algorithms and optical compensations implemented in `Phi Chancery` and the `golden-cyrillic` type lab.

---

## 1. Computational Typography & Curve Mathematics

### Donald E. Knuth — *Mathematical Typography* (1979) & *The METAFONTbook* (1986)
- **Source:** Gibbs Lecture, *Bulletin of the American Mathematical Society*, Vol. 1, No. 2 (1979), pp. 337–372.
- **Core insight:** Letterforms can be encoded as parametric mathematical programs—separating the *skeleton* (centerline geometry + proportions) from the *pen* (nib shape, angle, weight) so an entire coherent family emerges from one specification.
- **How applied here:** All vertical metrics, nib widths, angles, and contrast ratios live in [`math_phi.py`](../src/golden_cyrillic/math_phi.py) as exact functions of $\varphi$; the stroke geometry engine in [`strokes.py`](../src/golden_cyrillic/strokes.py) transforms skeletons into finished contours.

### John D. Hobby — *Digitized Brush Trajectories* (1985) & *Smooth, Easy to Compute Interpolating Splines* (1986)
- **Source:** Stanford University Ph.D. dissertation (1985); *Discrete & Computational Geometry* 1, 123–140 (1986).
- **Core insight:** Simulating a physical broad nib or brush requires computing exact polygonal/spline envelopes of a convex pen shape swept along smooth curves—avoiding naive circular brush-stamping artifacts.
- **How applied here:** Our `broad_nib_stroke` and `broad_nib_oval` compute the **analytical Minkowski sum envelope** of a rotated elliptical nib $M = R(\alpha)\,\mathrm{diag}(a^2, b^2)\,R(\alpha)^T$, producing exact flat-pen contrast modulation with chiseled elliptical caps.

### Raph Levien — *From Spiral to Spline: Optimal Techniques in Interactive Curve Design* (2009)
- **Source:** UC Berkeley Ph.D. dissertation (2009).
- **Core insight:** Visually "fair" calligraphic curves minimize abrupt curvature discontinuities ($G^2$ fairness), closely resembling Euler spirals and elastic splines rather than jagged piecewise arcs.
- **How applied here:** All bowls, Chancery almond counters, and diagonal sweeps use smooth cubic Bézier segments with continuous tangent transitions and arc-length reparameterization (`arc_param`) so stroke pressure never bunches up on tight bends.

---

## 2. Calligraphic Stroke Theory & Historical Proportions

### Gerrit Noordzij — *The Stroke: Theory of Writing* (*De streek*, 1985; English ed. Hyphen Press, 2005)
- **Core insight:** Every calligraphic contrast system reduces to two physical mechanisms:
  1. **Translation** (broad nib at a fixed angle: contrast depends on stroke direction).
  2. **Expansion** (flexible pointed nib or brush: contrast depends on hand pressure).
- **How applied here:**
  - Styles **01** and **04** are rooted in **Translation** (fixed golden/Kepler nib angles `31.7°` and `38.2°`), with *Phi Chancery* introducing a subtle `±8%` **Expansion** modulation along downstrokes and lifted terminals to capture authentic quill elasticity.
  - Styles **02**, **03**, **05**, and **06** operate via **Expansion** (arc-length pressure curves).

### Ludovico degli Arrighi — *La Operina* (1522) & Hermann Zapf — *About Alphabets* / *Zapf Chancery*
- **Core insight:** The Renaissance Chancery Italic (*Cancellaresca*) achieves aristocratic readability through slightly condensed, almond-shaped counters, compact lowercase bodies paired with tall flagged ascenders, and an energetic ~`7°–10°` forward lean.
- **How applied here:** Flagship typeface **Phi Chancery** uses `x-height = H / φ^1.5` (`48.6%`), `descender = H / φ^2.5` (`30.0%`, preserving `x-height / descender = φ`), Kepler nib angle `atan(1/√φ) = 38.17°`, and golden slant `atan(1/φ⁴) = 8.30°`.

### Frank E. Blokland — *On the Origin of Patterning in Movable Latin Type* (2016)
- **Source:** Ph.D. dissertation, Leiden University (2016).
- **Core insight:** Renaissance humanistic types were not spaced purely by "mystical intuition"; they relied on disciplined horizontal unitization and rhythmic consistency between internal counters and inter-letter sidebearings.
- **How applied here:** Sidebearings (`LSB`/`RSB`) in `Phi Chancery` are derived systematically from the core `n`-counter rhythm unit (`U_rhythm`), then refined with optical kerning pairs in the OpenType `kern` table.

### Luca Pacioli (*De Divina Proportione*, 1509) & Albrecht Dürer (*Underweysung der Messung*, 1525)
- **Historical context:** Early Renaissance attempts to construct Roman capitals with compass and straightedge established proportional thinking in type design, while demonstrating that strict unadjusted geometry appears stiff—requiring optical compensation.

---

## 3. Reading Psychophysics & Optical Illusions

### Gordon E. Legge & Charles A. Bigelow — *Does Print Size Matter for Reading?* (2011)
- **Source:** *Journal of Vision*, 11(5):8 (2011).
- **Core insight:** Reading fluency is governed by visual acuity, contrast sensitivity, and crowding—making open counters, consistent rhythm, and controlled contrast essential whenever a display script is used beyond single-word logos.

### Sofie Beier — *Reading Letters: Designing for Legibility* (2012) & Beier & Oderkerk (2021)
- **Source:** BIS Publishers (2012); empirical contrast/legibility studies at the Royal Danish Academy.
- **Core insights:**
  1. **Stroke contrast trade-off:** Extreme Didone contrast impedes rapid letter recognition, whereas moderate calligraphic contrast (`~3.5:1–5:1`) preserves structural clarity while keeping strong personality.
  2. **x-Height vs. Ascender distinctiveness:** Sufficient ascender headroom prevents confusion between pairs like `o/d`, `n/h`, `а/д`, `и/й`.
- **How applied here:** Our flagship installable font **Phi Chancery** calibrates contrast to `φ³·² ≈ 4.66:1` (crisp and jewel-like, yet legible in multi-line poetry and subheads) and preserves generous ascender/descender proportions (`φ^-1.5` and `φ^-2.5`).

### Optical Illusions Explicitly Compensated in Code
1. **Round & Pointed Overshoot (`1/φ⁸ ≈ 2.13%`):** Circular bowls (`O, О, C, С, o, о, e, е, a, а, d, р`) and sharp apices (`A, А, V, Л`) extend past baseline/cap/x-height so they align *perceptually* with flat stems.
2. **Horizontal-Vertical Illusion (`HV_COMP = 0.88`):** Because the human visual cortex perceives horizontal bars as heavier than verticals of equal mathematical thickness, horizontal crossbars (`А, Е, Н, П, Т, A, E, F, H, T, e, t`) are thinned by ~12%.
3. **Acute-Junction Dark-Spot Thinning (`14–22%`):** Diagonal-to-stem joins (`А, Ж, К, М, И, У, A, K, M, N, V, W, X, Y`) taper softly at the meeting vertex to avoid optical ink pooling.

---

## 4. Cyrillic Typographic Scholarship

### Alexandra Korolkova — *Живая типографика* (*Living Typography*) & Yuri Gordon — *Книга про буквы от А до Я* (*Book of Letters*)
- **Core insights:** Cyrillic is not "rotated Latin." Authentic Cyrillic calligraphy requires honoring the horizontal-heavy rhythm of `Д, Л, П, Т, Ц, Щ`, distinct calligraphic legs on `Д, Л, Я`, balanced multi-stem density in `Ж, Ш, Щ, Ы`, and legible humanist calligraphic forms for lowercase `а, б, в, г, д, ж, з, и, к, л, м, н, п, р, т, у, ф, ц, ч, ш, щ, ь, ы, ъ, э, ю, я` rather than mechanically tilting Latin glyphs.
- **How applied here:** Every Cyrillic uppercase and lowercase glyph in **Phi Chancery** is individually constructed for Cyrillic visual mass and balanced side-by-side with its Latin counterpart.
