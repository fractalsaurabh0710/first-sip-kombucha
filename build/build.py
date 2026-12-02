import math, html
from content import FACTORS

E = html.escape
sid = lambda f, s: f"s{f:02d}-{s}"

# ---------- radial map ----------
def radial_map():
    C, r0, r1, r2 = 690, 80, 232, 456
    slots = sum(len(f[3]) + 1 for f in FACTORS)
    step = 2 * math.pi / slots
    pt = lambda r, a: (C + r * math.cos(a), C + r * math.sin(a))
    out, k = [], 0.5
    for fi, (t, short, _, subs) in enumerate(FACTORS, 1):
        a0 = -math.pi / 2 + k * step
        angs = [a0 + i * step for i in range(len(subs))]
        af = sum(angs) / len(angs)
        fx, fy = pt(r1, af)
        x0, y0 = pt(r0, af)
        out.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{fx:.1f}" y2="{fy:.1f}"/>')
        for si, (st, sm, _) in enumerate(subs, 1):
            a = angs[si - 1]
            lx, ly = pt(r2, a)
            c1, c2 = pt((r1 + r2) / 2, af), pt((r1 + r2) / 2, a)
            out.append(f'<path d="M{fx:.1f},{fy:.1f}C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {lx:.1f},{ly:.1f}"/>')
            out.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="2.2" class="d"/>')
            deg = math.degrees(a)
            tx, ty = pt(r2 + 8, a)
            flip = math.cos(a) < 0
            rot, anchor = (deg + 180, "end") if flip else (deg, "start")
            out.append(f'<a href="#{sid(fi, si)}"><text x="{tx:.1f}" y="{ty:.1f}" dy=".35em" text-anchor="{anchor}" transform="rotate({rot:.2f} {tx:.1f} {ty:.1f})"><tspan class="n">{fi:02d}.{si}</tspan> {E(sm)}</text></a>')
        # factor label along the radius
        deg = math.degrees(af)
        lx, ly = pt(r1 - 12, af)
        flip = math.cos(af) < 0
        rot, anchor = (deg + 180, "start") if flip else (deg, "end")
        out.append(f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="5" class="f"/>')
        out.append(f'<a href="#f{fi:02d}"><text class="ft" x="{lx:.1f}" y="{ly:.1f}" dy=".35em" text-anchor="{anchor}" transform="rotate({rot:.2f} {lx:.1f} {ly:.1f})">{E(short)}</text></a>')
        k += len(subs) + 1
    out.append(f'<circle cx="{C}" cy="{C}" r="{r0}" class="c"/>')
    out.append(f'<text x="{C}" y="{C-14}" class="ct">The First-Sip</text><text x="{C}" y="{C+10}" class="ct">Kombucha</text><text x="{C}" y="{C+34}" class="cs">BRWeNA</text>')
    return f'<svg viewBox="0 0 {2*C} {2*C}" role="img" aria-label="Radial map of all factors and subfactors">{"".join(out)}</svg>'

# ---------- reference numbers ----------
def psi(T_c, v):
    T = T_c * 9 / 5 + 32
    return -16.6999 - 0.0101059*T + 0.00116512*T*T + 0.173354*T*v + 4.24267*v - 0.0684226*v*v

def co2_table():
    vols, temps = [2.0, 2.5, 3.0, 3.5], [1, 2, 4, 10, 20, 25, 30, 35]
    rows = "".join("<tr><td>%d °C</td>%s</tr>" % (t, "".join(f"<td>{max(psi(t,v),0)*0.0689476:.2f}</td>" for v in vols)) for t in temps)
    return f'<table class="num"><tr><th>Product temp</th>{"".join(f"<th>{v} vol</th>" for v in vols)}</tr>{rows}</table>'

def prime_table():
    rows = "".join(f"<tr><td>+{v}</td><td>{3.81*v:.1f}</td><td>{4.01*v:.1f}</td><td>+{0.26*v:.2f}%</td></tr>" for v in [0.5, 1.0, 1.5, 2.0, 2.3, 2.5])
    return f'<table class="num"><tr><th>CO₂ added (vol)</th><th>Sucrose needed (g/L)</th><th>or glucose (g/L)</th><th>Alcohol added (ABV)</th></tr>{rows}</table>'

def table(head, rows, cls=""):
    h = "".join(f"<th>{E(x)}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{E(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><tr>{h}</tr>{b}</table>'

SPEC = [
 ("Water", "Free chlorine 0 · TDS 50–150 ppm", "Every brew"),
 ("Tea", "4–6 g/L · 70:30 black:green · steep per 03.4", "Every brew"),
 ("Sugar", "60–80 g/L sucrose", "Every brew"),
 ("Sweet tea temp at inoculation", "≤30 °C", "Every batch"),
 ("pH at t=0", "≤4.6 (aim 4.0–4.2)", "Every batch · CCP"),
 ("F1 temperature", "24–27 °C ± 1", "Logged continuously"),
 ("pH during F1", "≤4.2 within 7 days", "Daily · CCP"),
 ("F1 endpoint pH", "2.9–3.2 (never <2.5)", "Daily from day 5"),
 ("Finished pH", "3.0–3.4", "Every batch"),
 ("Titratable acidity", "3.5–5.0 g/L as acetic", "Every batch"),
 ("Residual sugar", "25–35 g/L (lab-verified)", "Brix every batch · lab per recipe"),
 ("Ethanol at release", "≤0.3% ABV", "Lab"),
 ("Ethanol, end of shelf life", "≤0.5% ABV", "Lab, shelf-life study"),
 ("CO₂", "3.0 ± 0.2 vol @ 4 °C", "3 bottles per run"),
 ("Salt (if used)", "150–250 mg/L, not detectable", "Per recipe"),
 ("Dissolved O₂ at fill", "Below set baseline, trending down", "Every run"),
 ("Fill temperature", "1–4 °C", "Every run"),
 ("Storage", "≤4 °C", "Logged"),
 ("Nose at 4 °C", "Fruit/botanical then tea; no vinegar, yeast, solvent, sulfur", "Every batch"),
 ("Finish", "Clean, short; no mousy note on 15-s hold", "Every batch"),
 ("Triangle vs golden sample", "Not distinguishable", "Every batch"),
 ("Naive liking", "≥70% score ≥7/9 · ≥50% would re-drink", "Monthly"),
 ("Visual", "Bright; no strands or floaters", "Every run"),
]
HACCP = [
 ("Receive ingredients", "Pesticides, contaminants, foreign matter", "Approved suppliers + COA", "COA per lot", "Check on receipt", "Reject lot", "PRP"),
 ("Treat water", "Chemical, microbial", "Carbon / RO", "Potable; Cl = 0", "Strip test each brew", "Stop; fix treatment", "OPRP"),
 ("Brew tea", "Microbial", "Hot water", "≥90 °C (black)", "Probe", "Reheat", "CP"),
 ("Cool", "Culture death (quality)", "Cool before inoculating", "≤30 °C", "Probe", "Wait / cool", "CP"),
 ("Inoculate", "Pathogen growth", "Acidify with starter", "pH ≤4.6 at t=0", "pH meter, every batch", "Add starter/acid; re-measure", "CCP 1"),
 ("Ferment (F1)", "Pathogens if acidification fails", "Time · temp · pH", "pH ≤4.2 within 7 days", "Daily pH", "Not reached by day 7 → discard", "CCP 2"),
 ("Flavour / blend", "Microbes from inputs", "Pasteurised inputs; pH recheck", "pH ≤4.2 after blend", "pH meter", "Adjust or discard", "CCP 3"),
 ("Stabilise (if claimed)", "Survivors cause spoilage or refermentation", "Validated filtration / heat", "Validated parameters", "Run records; integrity test", "Re-process or divert", "CCP 4"),
 ("Fill & cap", "Glass fragments; over-pressure", "Breakage procedure; rated bottles", "Zero glass", "Inspection every run", "Stop; quarantine nearby bottles", "CCP 5"),
 ("Cold store & dispatch", "Refermentation: pressure, alcohol, spoilage", "Cold chain", "≤4 °C", "Data loggers", "Hold; test; assess", "CCP 6 (live)"),
 ("Clean", "Chemical residue", "Rinse verification", "No residue", "Test strips", "Re-rinse", "PRP"),
]
EQUIP = [
 ("Water", "Carbon filter or RO + remineraliser · TDS meter · chlorine strips", "Fixes the biggest hidden variable"),
 ("Brewing", "Stainless kettle with heating · 0.1 g and platform scales · probe thermometer · fine strainer", "Concentrate + cold-water dilution speeds cooling"),
 ("Fermentation", "Stainless (304/316) or food-grade fermenters, e.g. 4 × 100 L · temperature-controlled room · data loggers · fly-proof covers", "Same geometry for every vessel"),
 ("Cold", "Cold room or reach-in chillers ≤4 °C", "Non-negotiable for live product"),
 ("Blend & carbonate", "Cold blending tank · pressure-rated bright tank with carbonation stone · food-grade CO₂ + regulator", "Path C/D needs this"),
 ("Filtration", "Depth filter housing · 0.45 µm membrane cartridges · integrity test kit", "Stops in-bottle refermentation"),
 ("Filling", "Small counter-pressure filler · crown capper + crimp gauge · bottle rinser · date/batch coder", "Fizz consistency is won here"),
 ("QC bench", "pH meter + buffers · digital refractometer · titration kit (0.1 N NaOH) · CO₂ piercing gauge · DO meter · microscope + haemocytometer", "Lab partner for ethanol, sugar, micro"),
 ("Sensory", "Coded cups · 4 °C serving fridge · scorecards · off-flavour kit", "Quiet, odour-free corner"),
]
TRIALS = [
 ("T1", "Which water gives the steadiest ferment?", "Carbon-filtered vs RO + remineralised", "pH curve spread, panel", "Lower variance wins; tie → cheaper"),
 ("T2", "Best tea blend for body without bitterness?", "Black:green 100:0 / 70:30 / 50:50", "Panel body, bitterness, liking", "Highest naive liking"),
 ("T3", "Tea dose?", "4 / 5 / 6 g/L", "Ferment speed, bitterness", "Lowest dose with normal curve and body"),
 ("T4", "Sugar in F1?", "60 / 70 / 80 g/L", "Ethanol peak, TA, time to endpoint", "Lowest that hits endpoint in 10–14 days"),
 ("T5", "Fermentation temperature?", "24 / 26 / 28 °C", "Ethanol peak, solvent note, days to endpoint", "Cleanest profile"),
 ("T6", "Where to stop F1?", "Endpoint pH 2.9 / 3.05 / 3.2", "Naive liking, vinegar score", "Highest liking"),
 ("T7", "How sweet should the gateway be?", "Residual sugar 20 / 28 / 36 g/L at fixed TA", "Naive liking, ‘would re-drink’", "Lowest sugar within 0.3 points of the best"),
 ("T8", "Does salt help?", "0 / 150 / 250 mg/L", "Triangle (is salt detected?), liking", "Highest undetected level that lifts liking"),
 ("T9", "Which fizz route?", "Path A (bottle) vs Path C (forced)", "Lab ethanol, CO₂ spread, panel", "Must be ≤0.3% ABV and ±0.2 vol"),
 ("T10", "Live or stabilised?", "Live vs 0.45 µm vs flash-pasteurised", "Triangle, 90-day shelf life", "Per channel"),
 ("T11", "True shelf life?", "4 °C vs 30 °C storage, 90 days", "Full spec panel at each point", "First day out of spec, minus margin"),
 ("T12", "Best flavour form for the lead SKU?", "Juice / zest / extract / combination", "Aroma score, liking, cost", "Highest aroma at acceptable cost"),
]
TROUBLE = [
 ("Too vinegary", "Endpoint overshoot · warm room · too much surface · starter >20% · oxygen in bottle", "F1 log vs house curve", "Stop earlier; blend with younger batch"),
 ("Sweet and flat", "F1 stopped early", "Brix curve", "Extend F1 next time"),
 ("Flat bottles", "Warm fill · low priming · leaking caps · stabilised before conditioning", "CO₂ gauge; crimp gauge", "Chill before fill; fix capper"),
 ("Gushing", "Refermentation · particles · over-carbonation · warm storage", "Sediment, CO₂ at 4 °C, storage logs", "Filter; cold chain; check dose"),
 ("pH not dropping", "Cold room · weak starter · chlorine · low tea or sugar", "t=0 pH, temp log, water strip", "Fix cause; not ≤4.2 by day 7 → discard"),
 ("Mould on F1", "High t=0 pH · cold · contamination", "t=0 pH log", "Discard batch and culture; sanitise"),
 ("Solvent smell", "Heat · wild yeast", "Temperature log; microscope", "Cool room; refresh culture"),
 ("Hazy / yeasty", "No cold crash · old lees", "Turbidity", "Crash, rack, filter"),
 ("Disc forming in bottle", "Oxygen + live acetic bacteria", "DO, headspace", "CO₂ purge; filter"),
 ("Colour browning", "Oxygen · heat · light · vitamin C", "Storage records", "Amber glass; cold; no ascorbic"),
 ("Bitter", "Steep too long or hot · fine grade · pith", "Steep log", "Re-train steep; zest only"),
 ("In spec but tastes different", "Culture drift · new ingredient lot · water change", "Lot and water logs; triangle", "Refresh from mother; re-trial lot"),
 ("Ethanol over limit", "Residual sugar + live yeast + warmth", "Lab ethanol; storage temps", "Stabilise; forced CO₂; tighten cold chain"),
]
GLOSS = [
 ("AAB", "Acetic acid bacteria (Komagataeibacter, Gluconobacter, Acetobacter); turn ethanol into acetic acid using oxygen."),
 ("ABV", "Alcohol by volume, %."),
 ("Backslopping", "Using part of a finished batch to start the next."),
 ("Brix (°Bx)", "Dissolved solids by refractometer; over-reads sugar in finished kombucha."),
 ("Bright tank", "Pressure-rated tank for chilling, carbonating and holding finished product."),
 ("CCP", "Critical control point: a step where a limit must be met for safety."),
 ("Counter-pressure fill", "Filling against CO₂ pressure so the product keeps its fizz."),
 ("DO", "Dissolved oxygen."),
 ("F1 / F2", "Primary fermentation (sweet tea → kombucha) / secondary (in-bottle or tank conditioning)."),
 ("Golden sample", "Approved reference bottle used in every comparison."),
 ("Gushing", "Uncontrolled foaming on opening."),
 ("HPP", "High-pressure processing; non-thermal stabilisation."),
 ("Kahm", "Harmless film yeast; flat, white, wrinkled."),
 ("LAB", "Lactic acid bacteria."),
 ("Pellicle", "The cellulose disc (‘SCOBY’) made by Komagataeibacter."),
 ("SCOBY", "Symbiotic culture of bacteria and yeast."),
 ("Spunding", "Capping fermentation pressure with a valve to carbonate naturally in a tank."),
 ("TA", "Titratable acidity, g/L as acetic; what the tongue reads as sourness."),
 ("Triangle test", "Three cups, two alike; can tasters find the odd one?"),
 ("Volumes (CO₂)", "Litres of CO₂ per litre of liquid at standard conditions; 1 vol ≈ 1.96 g/L."),
]
SOURCES = [
 ("FSSAI — Compendium, Food Safety and Standards (Alcoholic Beverages) Regulations, updated 01-12-2025", "https://fssai.gov.in/upload/uploadfiles/files/Comp_Alcoholic_Beverages_01_12_2025.pdf"),
 ("Pennsylvania Dept. of Agriculture — Guidelines for brewing/bottling kombucha", "https://www.agriculture.pa.gov/consumer_protection/FoodSafety/manufacturing-packing-holding-distribution/Documents/Guidelines%20for%20brewing-bottling%20Kombucha.pdf"),
 ("New York State Agriculture & Markets — Kombucha processing", "https://agriculture.ny.gov/food-safety/kombucha-processing"),
 ("WA Health — Risk assessment and legislative requirements for fermented foods", "https://ahs.health.wa.gov.au/~/media/Corp/Documents/Health-for/Environmental-health/Food/PDF/Risk-assessment-and-legislative-requirements-for-fermented-foods-guideline.pdf"),
 ("NACCHO — Fermented foods (backslopping caution)", "https://www.naccho.org/uploads/full-width-images/Fermented-Foods.pdf"),
 ("A Review of N-Heterocycles: Mousy Off-Flavor in Sour Beer, J. Agric. Food Chem. 72(14)", "https://escholarship.org/uc/item/0q98m5tc"),
 ("Microbial communities of commercial kombucha (PMC9121233)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9121233"),
 ("Food Regulation Australia — Fermented beverages issues paper", "https://foodregulation.gov.au/sites/default/files/2023-09/fermented-beverages-issues-paper_0.pdf"),
 ("University of Debrecen — changes in refrigerated fresh kombucha", "https://dea.lib.unideb.hu/bitstreams/75531e32-2292-4c7b-a436-639d2b5cdcd3/download"),
 ("Beer52 — sensory description of THP (mousy)", "https://www.beer52.com/ferment/article/537/off-flavour-thp"),
 ("Kombucha Brewers International — Kombucha Kup categories", "https://kombuchabrewers.org/kombucha-kup/"),
 ("Malaysian Foodie — WonderBrew wins six World Kombucha Award medals (2025)", "https://www.malaysianfoodie.com/2025/11/wonderbrew-bags-6-world-kombucha-award-medals.html"),
 ("BevNET — World Kombucha Awards 2025: 360 products, 30 judges, judging criteria", "https://bevnet.com/pr/2025/11/13/a-canadian-ginger-beer-recipe-named-best-in-the-world"),
 ("The maple syrup odour of the candy cap mushroom (sotolon), Biochem. Syst. Ecol.", "https://doi.org/10.1016/j.bse.2012.02.027"),
 ("IP India — Geographical Indications registry", "https://search.ipindia.gov.in/GIRPublicSearch/"),
]
PROCESS = [
 ("Treat water", "Cl 0 · TDS 50–150", ""), ("Brew tea", "4–6 g/L · 90–95 °C", ""), ("Add sugar, cool", "60–80 g/L · ≤30 °C", ""),
 ("Inoculate", "pH ≤4.6 at t=0", "CCP"), ("Ferment F1", "24–27 °C · pH ≤4.2 by day 7", "CCP"), ("Endpoint", "pH 2.9–3.2", ""),
 ("Cold crash", "≤4 °C · settle · rack", ""), ("Blend", "To spec window", ""), ("Flavour", "Dose by Brix/TA · pH ≤4.2", "CCP"),
 ("Carbonate", "3.0 ± 0.2 vol", ""), ("Stabilise", "Filter / heat (if claimed)", "CCP"), ("Fill & cap", "1–4 °C · counter-pressure", "CCP"),
 ("Code & retain", "Batch code · retains", ""), ("Cold store", "≤4 °C", "CCP"), ("Dispatch", "Cold chain logged", ""),
]

INNOV_SCORE = [  # judges, drinkers, distinct, low risk, low cost, supply — first pass, 1–5
 ("Mushroom & methi", 4, 3, 5, 3, 4, 5), ("Karnataka GI series", 4, 5, 4, 4, 3, 3),
 ("Dhungar smoke", 3, 3, 5, 3, 5, 5), ("Single-estate tea", 5, 3, 3, 5, 3, 4),
 ("Solera reserve", 5, 2, 5, 2, 3, 5), ("Street-drink series", 2, 5, 3, 4, 5, 5),
 ("Sugarcane", 3, 4, 4, 2, 5, 4), ("Cascara", 4, 3, 4, 3, 4, 3), ("Forest-honey jun", 4, 4, 4, 3, 2, 3),
 ("Hops & curry leaf", 4, 3, 4, 3, 3, 3), ("Koji amazake", 3, 3, 4, 2, 4, 4),
 ("Colour-change serve", 1, 5, 2, 4, 4, 4), ("Porcini & pepper", 4, 2, 4, 3, 2, 2),
]
def innov_score():
    rows = sorted(((n, *s, 2*(s[0]+s[1]+s[2]) + s[3]+s[4]+s[5]) for n, *s in INNOV_SCORE), key=lambda r: -r[-1])
    return (f'<div class="ref innov"><h3>Choosing what to launch</h3><p>Score each idea 1–5 on six things. Judges, drinkers and distinctiveness count double, because they are why the idea exists; risk, cost and supply decide whether it can be made every time. Maximum 45. These are first-pass scores: redo them after each idea\'s first trial. A sensible start is one competition piece (single-estate or mushroom & methi), one customer line (GI series or street drinks), and the solera tank, because only time can make it.</p>'
            + table(["Idea", "Judges ×2", "Drinkers ×2", "Distinct ×2", "Low risk", "Low cost", "Supply", "Score"], [tuple(map(str, r)) for r in rows], "num") + '</div>')

def entries():
    out = []
    for fi, (t, short, intro, subs) in enumerate(FACTORS, 1):
        es = []
        for si, (st, sm, fields) in enumerate(subs, 1):
            dl = "".join(f'<dt>{E(k)}</dt><dd class="{"t" if k == "Target" else ""}">{E(v)}</dd>' for k, v in fields)
            es.append(f'<article class="e" id="{sid(fi, si)}"><h3><span>{fi:02d}.{si}</span>{E(st)}</h3><dl>{dl}</dl></article>')
        extra = innov_score() if short == "Innovation Lab" else ""
        out.append(f'<section class="factor" id="f{fi:02d}"><header><span class="big">{fi:02d}</span><div><h2>{E(t)}</h2><p>{E(intro)}</p></div></header>{"".join(es)}{extra}</section>')
    return "".join(out)

def contents():
    return "".join(f'<li><a href="#f{fi:02d}"><span>{fi:02d}</span>{E(t)}</a><small>{len(s)} subfactors</small></li>' for fi, (t, _, _, s) in enumerate(FACTORS, 1))

nsub = sum(len(f[3]) for f in FACTORS)
page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>BRWeNA — The First-Sip Kombucha · Complete Analysis</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,600&family=IBM+Plex+Sans:wght@400;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css"></head><body>
<main>
<header class="top">
 <p class="meta">BRWeNA · Product analysis · Draft 2 · December 2026 · Internal</p>
 <h1>The First-Sip Kombucha</h1>
 <p class="sub">Every factor that decides whether a first-time drinker loves kombucha on the first sip and wants it every day: the target, the science, the numbers, the controls.</p>
 <p class="stats"><span>{len(FACTORS)} factors</span><span>{nsub} subfactors</span><span>{nsub*6} data points</span><span>13 off-flavours</span><span>13 innovations</span><span>6 CCPs</span><span>12 trials</span></p>
</header>

<section class="thesis">
 <h2 class="label">The analysis in one paragraph</h2>
 <p class="lead">A first-timer rejects kombucha for five reasons: vinegar on the nose, a sour or strange finish, signs of ‘spoilage’ (floaters, haze, browning), a name that promised something else, and flat or erratic fizz. Each traces back to a controllable variable: endpoint, culture, oxygen, temperature, stabilisation, naming, carbonation route. The one hard trade-off is fizz against alcohol. Yeast makes CO₂ and ethanol in equal measure, so bottle conditioning alone tops out near 2 volumes if the product is to stay under 0.5% ABV. Reaching a soda-like 3 volumes takes forced carbonation or a hybrid. Everything else is discipline: a written spec, calibrated instruments, a golden sample, and a panel of people who have never tasted kombucha.</p>
 <h2 class="label">Non-negotiables</h2>
 <ol class="rules">
  <li>No vinegar on the nose at 4 °C.</li>
  <li>Nothing from the off-flavour list, ever.</li>
  <li>3.0 ± 0.2 volumes CO₂ in every bottle.</li>
  <li>≤0.3% ABV at release, ≤0.5% to the last day.</li>
  <li>pH ≤4.2 within 7 days; finished product 3.0–3.4.</li>
  <li>Indistinguishable from the golden sample, batch after batch.</li>
  <li>≥70% of first-timers score it 7/9 or higher.</li>
 </ol>
 <p class="note">All numeric targets are starting points drawn from fermentation science and industry practice. Confirm each one on the BRWeNA bench (Section 21) and settle regulatory points with an FSSAI consultant.</p>
</section>

<section class="map">
 <h2 class="label">Fig. 1 — The whole analysis on one map</h2>
 <figure>{radial_map()}</figure>
 <p class="cap">{len(FACTORS)} factors (inner ring) branch into {nsub} subfactors (outer ring). Every label links to its full entry below.</p>
</section>

<section class="process">
 <h2 class="label">Fig. 2 — The process, end to end</h2>
 <ol class="flow">{"".join(f'<li class="{"ccp" if c else ""}"><span>{i:02d}</span><b>{E(n)}</b><em>{E(l)}</em>{"<i>CCP</i>" if c else ""}</li>' for i, (n, l, c) in enumerate(PROCESS, 1))}</ol>
 <p class="cap">CCP = critical control point (food safety). Limits are detailed in Section 19.</p>
</section>

<nav class="toc"><h2 class="label">Contents</h2><ol>{contents()}
 <li><a href="#r17"><span>17</span>Reference numbers</a><small>formulas · tables</small></li>
 <li><a href="#r18"><span>18</span>Master specification</a><small>{len(SPEC)} parameters</small></li>
 <li><a href="#r19"><span>19</span>HACCP plan</a><small>{len(HACCP)} steps</small></li>
 <li><a href="#r20"><span>20</span>Equipment</a><small>{len(EQUIP)} stations</small></li>
 <li><a href="#r21"><span>21</span>Bench trials</a><small>{len(TRIALS)} experiments</small></li>
 <li><a href="#r22"><span>22</span>Troubleshooting</a><small>{len(TROUBLE)} symptoms</small></li>
 <li><a href="#r23"><span>23</span>Glossary</a><small>{len(GLOSS)} terms</small></li>
 <li><a href="#r24"><span>24</span>Is this complete?</a><small>coverage</small></li>
 <li><a href="#r25"><span>25</span>Sources</a><small>{len(SOURCES)} references</small></li>
</ol></nav>

{entries()}

<section class="ref" id="r17"><header><span class="big">17</span><div><h2>Reference numbers</h2><p>The arithmetic behind the targets.</p></div></header>
 <h3>Carbonation: bar gauge needed to hold a given CO₂ level</h3>
 <p>Use it two ways: as the forced-carbonation setting at cold temperatures, and as the pressure a sealed bottle reaches when it warms up. Computed from the standard brewing carbonation equation; values at 30–35 °C are extrapolated.</p>
 {co2_table()}
 <h3>Natural fizz costs alcohol</h3>
 <p>Each gram of sugar fermented gives ~0.51 g CO₂ and ~0.51–0.54 g ethanol. 1 vol CO₂ ≈ 1.96 g/L. These are theoretical maximums; real yields run slightly lower.</p>
 {prime_table()}
 <p class="box">Natural-fizz budget = (0.5% − safety margin − base ABV) ÷ 0.26 per vol.<br>Example: base 0.1%, margin 0.1% → 0.3 ÷ 0.26 ≈ 1.2 vol added → about 2 vol total. Reaching 3 vol needs forced CO₂.</p>
 <h3>Titratable acidity</h3>
 <p class="box">TA (g/L as acetic) = titre (ml NaOH) × normality × 60.05 ÷ sample (ml)<br>Example: 10 ml sample, 0.1 N NaOH, titre 7.5 ml → 7.5 × 0.1 × 60.05 ÷ 10 = 4.5 g/L</p>
 <h3>Blending two batches to a target</h3>
 <p class="box">Fraction of batch A = (target − B) ÷ (A − B)<br>Example: TA target 4.2; A = 5.0, B = 3.6 → (4.2 − 3.6) ÷ (5.0 − 3.6) = 0.43 → 43% A + 57% B</p>
 <h3>Capacity</h3>
 <p class="box">2,500 bottles × 0.25 L = 625 L/month packaged<br>+15% starter retained, +10% losses ≈ 800 L sweet tea/month<br>F1 10–14 days ≈ 2 cycles/month → ≈400 L fermenter capacity (e.g. 4 × 100 L, staggered weekly)</p>
 <h3>Per 250 ml serve (estimates; confirm by lab)</h3>
 <p class="box">Sugar at 30 g/L → 7.5 g ≈ 30 kcal (+ a little from acids)<br>Caffeine: black tea ~2–4% caffeine, 5 g/L, ~70–80% extracted, diluted by flavouring → roughly 20–30 mg</p>
</section>

<section class="ref" id="r18"><header><span class="big">18</span><div><h2>Master specification</h2><p>Gateway SKU, starting targets.</p></div></header>
 {table(["Parameter", "Target", "Check"], SPEC)}</section>

<section class="ref" id="r19"><header><span class="big">19</span><div><h2>HACCP plan</h2><p>Draft for review with a food-safety consultant. Limits follow guidance used by kombucha regulators abroad: ferment to pH ≤4.2; if not reached within 7 days, discard.</p></div></header>
 {table(["Step", "Hazard", "Control", "Critical limit", "Monitor", "Corrective action", "Type"], HACCP, "wide")}</section>

<section class="ref" id="r20"><header><span class="big">20</span><div><h2>Equipment</h2><p>For ~2,500 bottles a month.</p></div></header>
 {table(["Station", "Items", "Note"], EQUIP)}</section>

<section class="ref" id="r21"><header><span class="big">21</span><div><h2>Bench trials</h2><p>Run in order; each locks one variable before the next. Change one thing at a time.</p></div></header>
 {table(["#", "Question", "Levels", "Read-outs", "Decision rule"], TRIALS, "wide")}</section>

<section class="ref" id="r22"><header><span class="big">22</span><div><h2>Troubleshooting</h2><p>Causes listed most likely first.</p></div></header>
 {table(["Symptom", "Likely causes", "Check first", "Fix"], TROUBLE, "wide")}</section>

<section class="ref" id="r23"><header><span class="big">23</span><div><h2>Glossary</h2></div></header>
 <dl class="gloss">{"".join(f"<dt>{E(a)}</dt><dd>{E(b)}</dd>" for a, b in GLOSS)}</dl></section>

<section class="ref" id="r24"><header><span class="big">24</span><div><h2>Is this complete?</h2><p>For the product, yes: from water to the last sip, including safety, quality and the drinker. Some things are deliberately outside it, and some can only be settled at the bench.</p></div></header>
 <div class="cols">
  <div><h3>Covered</h3><ul><li>Taste target and sensory design</li><li>Microbiology and culture management</li><li>Every raw material</li><li>Fermentation control</li><li>Flavour system</li><li>Carbonation, all four routes</li><li>Alcohol compliance</li><li>13 off-flavours</li><li>Stability and cold chain</li><li>Packaging and filling</li><li>Food safety and HACCP</li><li>Measurement and QC</li><li>Sensory programme</li><li>Drinker and habit</li><li>Operations at scale</li><li>13 flavour innovations</li></ul></div>
  <div><h3>Outside this analysis</h3><ul><li>Pricing and unit economics</li><li>Brand identity and design</li><li>Distribution contracts</li><li>Fundraising</li></ul></div>
  <div><h3>Only the bench can answer</h3><ul><li>Our culture's ethanol curve</li><li>Residual CO₂ after our F1</li><li>Best endpoint pH for first-timers</li><li>Lowest sugar first-timers still love</li><li>Can first-timers tell live from stabilised?</li><li>Our real shelf life</li><li>Lab caffeine and nutrition values</li><li>FSSAI licence category (consultant)</li></ul></div>
 </div></section>

<section class="ref" id="r25"><header><span class="big">25</span><div><h2>Sources</h2></div></header>
 <ol class="src">{"".join(f'<li><a href="{u}">{E(t)}</a></li>' for t, u in SOURCES)}</ol>
 <p class="note">Carbonation figures use the standard brewing carbonation equation. Off-flavour thresholds are approximate values reported for beer and wine. Starting targets reflect common fermentation practice and must be verified on the bench.</p></section>

<footer>BRWeNA · The First-Sip Kombucha · Draft 2</footer>
</main></body></html>"""
open(__import__("pathlib").Path(__file__).resolve().parent.parent / "index.html", "w", encoding="utf-8").write(page)
print("subs", nsub)
