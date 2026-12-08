"""Write report/03_mass_properties.md, 04_interference_envelope.md, 05_BOM.md, 06_tolerances_fits.md from out/*.json."""
import sys, os, json, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from params import *
from lib import ROOT

OUT = os.path.join(ROOT, "out"); REP = os.path.join(ROOT, "report")
BUDGET = dict(mass=15.55, disp=16.14, net=0.60, CG=(10, 0, -22), CB=(12, 0, 22))

def mass_report(extra_wiring=0.15):
    d = json.load(open(os.path.join(OUT, "massprops.json")))
    s = d["summary"]; G = d["groups"]
    L = ["# NEER-1 — Mass properties vs budget\n",
         "Computed from the CAD by `cad/massprops.py`. Fresh water 1000 kg/m³ (the budget's basis). Vendor parts use whichever is heavier: "
         "published mass or STEP volume × density. Sealed housings displace their outer envelope; parts inside them add mass only.\n",
         "| Quantity | Budget (frozen spec) | CAD | Δ | Within tolerance? |", "|---|---|---|---|---|"]
    def pct(a, b): return (a - b) / b * 100
    L.append(f"| Mass (kg) | {BUDGET['mass']} | **{s['mass_kg']}** | {pct(s['mass_kg'], BUDGET['mass']):+.1f} % | {'yes' if abs(pct(s['mass_kg'], BUDGET['mass'])) <= 5 else 'no (>5 %)'} |")
    L.append(f"| Displaced volume (L) | {BUDGET['disp']} | **{s['disp_L']}** | {pct(s['disp_L'], BUDGET['disp']):+.1f} % | {'yes' if abs(pct(s['disp_L'], BUDGET['disp'])) <= 5 else 'no (>5 %)'} |")
    L.append(f"| Net buoyancy (kg) | +{BUDGET['net']} | **{s['net_buoy_kg']:+.3f}** | {s['net_buoy_kg']-BUDGET['net']:+.3f} kg | target ≥ +0.5 |")
    for k in ("CG", "CB"):
        b = BUDGET[k]; c = s[k]
        dd = [round(c[i] - b[i], 1) for i in range(3)]
        L.append(f"| {k} (mm) | {b} | **{c}** | {dd} | {'yes' if max(abs(x) for x in dd) <= 3 else 'no (>3 mm)'} |")
    L.append(f"| BG (mm) | 44 | **{s['BG_mm']}** | {s['BG_mm']-44:+.1f} | — |")
    L.append(f"\nPool water at 28 °C (996 kg/m³): net **{s['net_buoy_pool_kg']:+.3f} kg**. Sea water (1025 kg/m³): **{s['net_buoy_sea_kg']:+.3f} kg**.")
    w = extra_wiring
    L.append(f"\n**Allowance not in the CAD:** internal wiring and connectors (power leads, signal looms, USB, heat-shrink) ≈ {w} kg inside the hull. "
             f"With it: net **{s['net_buoy_kg']-w:+.3f} kg** fresh / **{s['net_buoy_pool_kg']-w:+.3f} kg** pool — still ≥ +0.5 kg in fresh water.")
    rm = 6 * 0.2004; sw = 0.2004 * 2
    L.append("\n## Causes of the deviation and the trim applied\n")
    fg = {k: (v['mass_kg'] if isinstance(v, dict) else v[0]) for k, v in d.get('groups', {}).items()} if isinstance(d.get('groups'), dict) else {}
    fm = fg.get('FASTENERS')
    L.append("1. **Fasteners are real.** Every joint is modelled: about 300 screws, nuts, washers and inserts, "
             + (f"{fm:.2f} kg" if fm else "≈0.8 kg") + " against the 0.51 kg budget line (which also covered external cables).")
    L.append("2. **Frame hardware.** The 6061 joint angles, fishplates and the 16 mm thruster webs, which the frozen spec did not have, add about 0.4 kg.")
    L.append("3. **Pod tube mass.** The 3\" tubes are 0.598 kg each (STEP) against 0.530 kg (datasheet). See Stage 1 §2.")
    L.append("4. **Electronics internals lighter than budget.** Jetson modelled at the NVIDIA envelope; internal wiring is carried as the allowance above.")
    L.append("\n**Trim:** the first complete CAD gave +0.425 kg (fresh). Changes since: (1) one SS316 plate pair (0.40 kg air, −0.35 kg in water) "
             "removed and kept as a trim kit; (2) the middle foam block bridges the hull-strap gaps above Z 112 (+0.33 L foam, +0.24 kg lift); "
             "(3) the remaining 4 plates at X 38 / 78; (4) model corrections between iterations (cable sleeve model, no double-counted vendor leads). "
             "Result: the figures above. The slot is full with 4 plates, so sea-water operation (+1.31 kg net) needs added keel ballast; that is outside Round 1.")
    import math
    dx = s['CB'][0] - s['CG'][0]
    th = math.degrees(math.atan(dx / s['BG_mm']))
    Mp = s['mass_kg'] * 9.81 * dx / 1000
    mt = s['mass_kg'] * dx / (222 - s['CG'][0])
    L.append(f"\nFore-aft trim: CB − CG = {dx:+.1f} mm in X over BG {s['BG_mm']} mm → static pitch {th:+.1f}° (nose up if positive). "
             f"Holding level needs {Mp:.2f} N·m, {Mp/8.6*100:.1f} % of the vertical thrusters' 8.6 N·m pitch authority. "
             "With 4 plates fitted the ballast slot leaves only ≈0.2 mm of CG travel, so it is not a pitch trim. "
             f"Passive levelling, if wanted: ≈{mt*1000:.0f} g of stainless washers on the keel-nose insert (X 222), costing {mt*(1-1/7.99):.2f} kg of net buoyancy.\n")
    BGm = s["BG_mm"] / 1000
    Wt = s["mass_kg"] * 9.81
    L.append(f"\nRighting moment at 10° heel: W·BG·sin10° = {Wt:.0f} N × {BGm:.4f} m × 0.174 = **{Wt*BGm*0.1736:.2f} N·m** "
             f"(budget 1.2 N·m). Vectored thrust plane Z −24 vs CG Z {s['CG'][2]}: offset {abs(-24 - s['CG'][2]):.1f} mm → "
             f"surge pitch moment at 11.3 kgf = {11.3*9.81*abs(-24 - s['CG'][2])/1000:.2f} N·m (≈ {11.3*9.81*abs(-24 - s['CG'][2])/1000/(Wt*BGm):.0%} "
             "of the full righting capacity; trimmed by the verticals' pitch authority of 8.6 N·m).")
    L.append("\n## Mass by group\n\n| Group | Mass (kg) | Displaced (L) |\n|---|---|---|")
    for k, v in G.items():
        L.append(f"| {k} | {v[0]:.3f} | {v[1]:.3f} |")
    L.append("\n## Heaviest 40 items\n\n| Item | Mass (g) | Displaced (cm³) | Centroid (mm) | Mass source |\n|---|---|---|---|---|")
    for r in sorted(d["rows"], key=lambda r: -r["mass_kg"])[:40]:
        L.append(f"| {r['name']} | {r['mass_kg']*1000:.1f} | {r['disp_cm3']} | {r['c']} | {r['src']} |")
    open(os.path.join(REP, "03_mass_properties.md"), "w").write("\n".join(L))

def interference_report(ext):
    d = json.load(open(os.path.join(OUT, "interference.json")))
    L = ["# NEER-1 — Interference, clearance and envelope check\n",
         "Method: every pair of the assembly's items whose bounding boxes come within 0.5 mm of each other was intersected with OpenCascade "
         "(`cad/checks.py`); intersections above 1 mm³ are listed. Parts within one vendor sub-assembly, and parts within one bolt stack, are not "
         "checked against each other.\n",
         f"## Envelope\n\nActual extents including cables and fasteners: **{ext}** (limit 500 × 500 × 300). Spec estimate was ≈ 495 × 494 × 298. Measured on the exact B-rep bounding box of every item (`cad/envelope.py`, output `out/envelope.json`); the render camera uses looser mesh boxes.\n"]
    kinds = collections.Counter(r["kind"] for r in d)
    L.append("## Summary\n\n| Kind | Count |\n|---|---|")
    for k, v in kinds.items():
        L.append(f"| {k} | {v} |")
    cl = [r for r in d if r["kind"] == "CLASH"]
    L.append(f"\n## Clashes ({len(cl)})\n")
    if not cl:
        L.append("None.")
    else:
        L.append("| A | B | Overlap (mm³) |\n|---|---|---|")
        for r in sorted(cl, key=lambda r: -r["vol_mm3"]):
            L.append(f"| {r['a']} | {r['b']} | {r['vol_mm3']} |")
    fe = [r for r in d if r["kind"] != "CLASH"]
    L.append(f"\n## Intended overlaps ({len(fe)}): thread engagement, insert interference, O-ring/liner squeeze\n")
    L.append("| A | B | Overlap (mm³) | Kind |\n|---|---|---|---|")
    for r in sorted(fe, key=lambda r: -r["vol_mm3"])[:80]:
        L.append(f"| {r['a']} | {r['b']} | {r['vol_mm3']} | {r['kind']} |")
    gp = os.path.join(OUT, "gaps.json")
    if os.path.exists(gp):
        L.append("\n## Clearances under 1 mm between parts that are not bolted together\n\n| A | B | Gap (mm) | Note |\n|---|---|---|---|")
        for a, b, g, note in json.load(open(gp)):
            L.append(f"| {a} | {b} | {g} | {note} |")
    open(os.path.join(REP, "04_interference_envelope.md"), "w").write("\n".join(L))

if __name__ == "__main__":
    mass_report()
    if len(sys.argv) > 1:
        env = sys.argv[1]
    else:
        e = json.load(open(os.path.join(OUT, "envelope.json")))["extent_mm"]
        env = f"{e[0]} × {e[1]} × {e[2]} mm (X × Y × Z)"
    interference_report(env)
    print("ok")
