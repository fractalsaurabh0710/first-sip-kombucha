# BRWeNA — The First-Sip Kombucha (complete product analysis)

## What this is
A single-page, black-and-white analysis of everything that makes BRWeNA kombucha a drink a first-time kombucha drinker loves on the first sip and wants daily: taste target, microbiology, raw materials, fermentation, flavour, fizz, alcohol control, off-flavours, stability, packaging, food safety, QC, sensory, the drinker, operations. BRWeNA is a Bengaluru kombucha brand (co-founders Saurabh and Prerna), planning a nano brewery near Budigere Cross at ~2,500 bottles/month.

## Files
- `build/content.py` — **all the analysis text**. 16 factors → 134 subfactors, each with 6 fields (Science · Why it matters · Target · Measure · Control · Failure → fix; off-flavours use Tastes like · Compound · Cause · Catch it · Prevent · If found; factor 16, Flavour Innovation Lab, uses The idea · For the judges · For drinkers · How to make it · Watch out · First trial). The innovation scoring table (`INNOV_SCORE`) lives in build.py.
- Live site: https://fractalsaurabh0710.github.io/first-sip-kombucha/ (GitHub Pages from `main`; push to publish).
- `build/build.py` — generates `index.html`: radial map (Fig. 1), process flow (Fig. 2), factor entries, and reference sections 17–25 (CO₂ pressure table, priming→alcohol table, formulas, master spec, HACCP, equipment, bench trials, troubleshooting, glossary, coverage, sources). Tables for these live in build.py.
- `index.html` — generated output. **Never edit by hand**; edit content.py/build.py and rebuild.
- `styles.css` — all styling.

## Build
```
python build/build.py
```
(On Windows `py build/build.py` also works.) Then open `index.html` in a browser. No dependencies beyond Python 3.

## Design rules (the user's explicit choices)
- Black and white only. No colour, no animation, no transitions, no JavaScript.
- One scrolling page; everything visible, nothing behind clicks.
- Minimal, editorial look: Newsreader (headings), IBM Plex Sans (body), IBM Plex Mono (labels/numbers).
- Code as minimal as possible.

## Writing rules
- Plain, natural human voice. No buzzwords or "AI slop" phrasing.
- Dense and specific: numbers, methods, frequencies, fixes.
- Every numeric target is a *starting point* to confirm on the bench; say so where it matters.
- No health claims anywhere (BRWeNA public-content rule). Don't mention internal partners or NDAs.
- Only cite sources that were actually checked; add them to `SOURCES` in build.py.

## Key facts already established (keep consistent)
- FSSAI: ≤0.5% ABV = non-alcoholic; >0.5% to 15% = alcoholic ready-to-drink. Internal release limit ≤0.3%. No dedicated FSSAI kombucha standard was confirmed — licence category to be settled with a consultant.
- Food-safety CCP (US regulator guidance): pH ≤4.6 at t=0; ferment to pH ≤4.2, discard if not reached within 7 days; finished product ≥2.5 (our window 3.0–3.4).
- Fizz vs alcohol: +1 vol CO₂ ≈ 3.8 g/L sucrose ≈ +0.26% ABV. Natural-only fizz tops out ≈2 vol under 0.5% ABV; 3.0 ± 0.2 vol target needs forced carbonation or hybrid.
- CO₂ pressures come from the standard brewing carbonation equation (`psi()` in build.py): 3.0 vol ≈ 1.04 bar @2 °C, 1.19 bar @4 °C, 3.30 bar @30 °C.
- Mousy taint isn't smellable at kombucha pH — detect on the finish (15-s hold test).

## After any change
1. Rebuild.
2. Open `index.html`; check the radial map labels don't collide or overflow (more subfactors per factor = tighter spacing; map geometry is in `radial_map()`), and check a phone-width view.
3. Section numbers are referenced inside the text ("see Section 17", "see 05.5") — if you add, remove or reorder factors, update those cross-references.

## Open work (from Section 24)
Bench trials T1–T12 in Section 21 will replace starting targets with BRWeNA's own numbers: culture ethanol curve, residual CO₂ after F1, best endpoint pH for first-timers, lowest acceptable sugar, live vs stabilised, real shelf life, lab caffeine/nutrition, FSSAI category.
