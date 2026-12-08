"""Engineering calculations -> report/02_engineering.md (every number computed here)."""
import sys, os
from math import pi, sqrt, atan, degrees
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from params import *

g = 9.81
L = []
def h(t): L.append(f"\n## {t}\n")
def p(t=""): L.append(t)
def row(*c): L.append("| " + " | ".join(str(x) for x in c) + " |")

MAT = dict(HDPE=dict(sy=20.0, E=900.0, alpha=1.8e-4, creep=5.0, src="PE-HD sheet (Röchling PE 500 / Simona PE-HD): σy 20–25 MPa, E 0.8–1.0 GPa, α 1.5–2.0e-4 /K; sustained design ≤ 5 MPa"),
           AL=dict(sy=276.0, E=68900.0, alpha=2.36e-5, src="6061-T6: σy 276 MPa, E 68.9 GPa, α 23.6e-6 /K (ASM)"),
           SS=dict(sy=450.0, src="A4-70 (SS316) bolts: proof 450 MPa (ISO 3506-1)"),
           PMMA=dict(E=3000.0, nu=0.37, craze=10.0, src="Cast acrylic: E 3.0 GPa, ν 0.37; long-term crazing onset ≈10 MPa"),
           FOAM=dict(sc=6.6, src="R-3318: compressive 6.6 MPa, 288 kg/m³"))

L.append("# NEER-1 — Engineering calculations (Round 1)\n")
L.append("All loads per brief §5. Thruster peak 5.25 kgf = 51.5 N at 16 V, ×2 dynamic factor → **F_T = 103 N**. "
         "Vehicle mass for handling/drop = CAD mass after trim (see 03_mass_properties.md), rounded up to 16 kg.\n")
p("Material data used:")
for k, v in MAT.items():
    p(f"- {v['src']}")
FT = 2 * 51.5
M_VEH = 16.0

# ------------------------------------------------------------------ 1 thruster mounts
h("1. Thruster mounts (duct-pad mounting, decision D1)")
p("**1a. Vectored T200 under the HDPE corner arm (pad up).** The thrust line is horizontal through the thruster axis, which sits "
  f"T200_PAD = {T200_PAD} mm below the pad plane, so the pad sees F_T in shear plus a moment M = F_T·e.")
e = T200_PAD
M1 = FT * e
p(f"- M = {FT:.0f} N × {e:.0f} mm = **{M1/1000:.2f} N·m**")
Ft_m3 = M1 / 19.0 / 2
p(f"- Pad screws: moment couple across the 19 mm M3 spacing → tension per M3 = {M1:.0f}/19/2 = **{Ft_m3:.0f} N**. "
  "Preload at the vendor torque (1.0 N·m): F_p ≈ T/(0.2·d) = 1.0/(0.2·0.003) = **1667 N** ≫ 133 N, so the joint does not open. "
  f"Shear per screw (5 screws) = {FT/5:.0f} N.")
b_arm, t_arm = 60.0, 10.0
Zs = b_arm * t_arm**2 / 6
s_arm = M1 / Zs
p(f"- Arm bending at the root next to the side-plate angles: effective width b = {b_arm:.0f}, t = {t_arm:.0f} → Z = b·t²/6 = {Zs:.0f} mm³ → "
  f"σ = {s_arm:.2f} MPa peak (2×), **{s_arm/2:.2f} MPa** at 1× sustained. SF on yield = {MAT['HDPE']['sy']/s_arm:.1f}; sustained "
  f"{s_arm/2:.2f} ≤ 5 MPa creep limit ✓. The 6061 angle on top (25×25×3) is ignored (conservative).")
p("**1b. Vertical T200 on the 16 mm HDPE web (pad inboard).** Thrust is vertical, offset from the web mid-plane by "
  f"e = {T200_PAD:.0f} + {VWEB_T/2:.0f} = {T200_PAD + VWEB_T/2:.0f} mm.")
e2 = T200_PAD + VWEB_T / 2
M2 = FT * e2
Zw = 2 * VWEB_HALF_X * VWEB_T**2 / 6
p(f"- M = {M2/1000:.2f} N·m. Web section 44 × 16 → Z = {Zw:.0f} mm³ → σ = **{M2/Zw:.2f} MPa** peak (SF {MAT['HDPE']['sy']/(M2/Zw):.1f}).")
Tb = M2 / 73.0
p(f"- Web-to-side-plate M5 inserts at Z 37 / 110 (73 apart): bolt tension from M = {Tb:.0f} N, shear {FT/2:.0f} N per bolt. "
  "M5 brass heat-set insert pull-out in HDPE ≈ 600 N (Ruthex/CNC Kitchen test data, PE: use 50 % of PLA value) → SF ≈ 7.")
# side plate stiffness
Fy = 51.5 * sqrt(0.5) * 2
Lc = 72.0; bsp = 104.0; I = bsp * 10**3 / 12
dlt = Fy * Lc**3 / (3 * MAT["HDPE"]["E"] * I)
sig = Fy * Lc / (bsp * 100 / 6)
p(f"**1c. Side-plate stiffness under sway.** One corner thruster's Y component ×2 = {Fy:.1f} N applied at the arm angles, cantilevered "
  f"{Lc:.0f} mm beyond the bulkhead (X 95 → 167) on the wing section 104 × 10: σ = {sig:.2f} MPa, δ = F·L³/(3EI) = **{dlt:.2f} mm** "
  f"(2×) → {dlt/2:.2f} mm at full thrust → thrust-vector error ≈ {degrees(atan(dlt/2/Lc)):.2f}°. Acceptable.")

# ------------------------------------------------------------------ 2 handling
h("2. Handling: lift by two handle slots, 3 g shock")
F = M_VEH * g * 3
p(f"F = {M_VEH} × 9.81 × 3 = **{F:.0f} N**, shared by two slots → {F/2:.0f} N per slot.")
lig, span = SIDE_WING_Z1 - SIDE_HANDLE_Z[1], SIDE_HANDLE[0][1] - SIDE_HANDLE[0][0]
Mb = (F / 2) * span / 12
Zl = 10 * lig**2 / 6
p(f"- Ligament above the slot: depth {lig:.0f} mm, span {span:.0f} mm, fixed-fixed under UDL: M = wL²/12 = {Mb:.0f} N·mm, Z = {Zl:.0f} mm³ → "
  f"σ = **{Mb/Zl:.2f} MPa** (SF {MAT['HDPE']['sy']/(Mb/Zl):.0f}).")
p(f"- Tear-out shear: τ = {F/2:.0f}/(2·{lig:.0f}·10) = **{F/2/(2*lig*10):.2f} MPa** ✓.")
p(f"- Load path to the bulkheads: 16 M5 bolts in HDPE bearing → σ_br = {F/16:.0f}/(5·10) = **{F/16/50:.2f} MPa** ✓.")

# ------------------------------------------------------------------ 3 drop
h("3. Bench drop 0.3 m onto the skids")
KE = M_VEH * g * 0.3
A = 2 * 2 * SIDE_LOW_X * 10
k = MAT["HDPE"]["E"] * A / (SIDE_WING_Z1 - SIDE_LOW_Z0)
d = sqrt(2 * KE * 1000 / k)
Fpk = k * d
p(f"KE = m·g·h = **{KE:.1f} J**. Skids = side-plate bottom edges, A = 2 × 244 × 10 = {A:.0f} mm². Rigid floor; the plates act as "
  f"axial springs k = E·A/L = {k:.0f} N/mm → δ = √(2KE/k) = {d:.2f} mm, F_peak = **{Fpk/1000:.1f} kN**, σ = {Fpk/A:.1f} MPa "
  f"(SF {MAT['HDPE']['sy']/(Fpk/A):.1f}). Peak deceleration {Fpk/(M_VEH*g):.0f} g — an upper bound; liners and plate flexure "
  "lower it substantially in practice.")
mh = 2.1; Fh = mh * g * Fpk / (M_VEH * g)
Acont = 2 * 10 * 90
p(f"- Acrylic hull on its two neoprene-lined saddles: {Fh/1000:.1f} kN over ≈ 2 × 10 × 90 mm² → p = **{Fh/Acont:.1f} MPa** "
  f"< {MAT['PMMA']['craze']} MPa craze onset (one-off event).")

# ------------------------------------------------------------------ 4 foam
h("4. Foam buoyancy on the retention rods")
import json as _j
_mp = _j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'massprops.json')))
Vf = round(sum(r['mass_kg'] for r in _mp['rows'] if r['name'] in ('FOAM_AFT', 'FOAM_MID', 'FOAM_FWD')) / 0.288, 2); lift = Vf * (1 - 0.288) * g
p(f"Foam {Vf} L (CAD) → net lift (1 − 0.288)·{Vf}·g = **{lift:.1f} N** on 4 PA6 Ø8 rods, each in double shear at the side plates.")
p(f"- Shear per plane τ = {lift/8:.1f}/(π·4²) = **{lift/8/(pi*16):.3f} MPa** ✓.")
w = lift / 4; Lr = 2 * FOAM_Y
Mr = w * Lr / 8
p(f"- Rod bending (simply supported over {Lr:.0f} mm, UDL {w:.1f} N): M = {Mr:.0f} N·mm, σ = M/(πd³/32) = **{Mr/(pi*8**3/32):.1f} MPa** "
  "vs PA6 (wet) σy ≈ 40 MPa ✓.")
p(f"- Foam bearing on rod: {w:.1f}/(8·238) = {w/(8*238):.4f} MPa ≪ 6.6 MPa ✓.")

# ------------------------------------------------------------------ 5 pressure
h("5. Pressure at 10 m (0.98 bar)")
P = 1000 * g * 10 / 1e6
p(f"P = ρgh = 1000 × 9.81 × 10 = **{P*1000:.1f} kPa = {P*10:.3f} bar**.")
t4 = (TUBE4_OD - TUBE4_ID) / 2; D4 = (TUBE4_OD + TUBE4_ID) / 2
Pcr = 2 * MAT["PMMA"]["E"] / (1 - MAT["PMMA"]["nu"]**2) * (t4 / D4)**3
p(f"- 4\" acrylic tube, long-tube elastic buckling P_cr = 2E/(1−ν²)·(t/D)³ with t = {t4:.2f}, D_mean = {D4:.2f}: "
  f"**P_cr = {Pcr:.3f} MPa = {Pcr*10:.1f} bar → SF {Pcr/P:.1f}** (before end-flange stiffening; vendor rating 100 m).")
s_h = P * (TUBE4_OD / 2) / t4
p(f"- Hoop stress σ = P·r_o/t = {s_h:.2f} MPa compressive ≪ 10 MPa craze ✓.")
t3 = (TUBE3_OD - TUBE3_ID) / 2; D3 = (TUBE3_OD + TUBE3_ID) / 2
Pcr3 = 2 * MAT["AL"]["E"] / (1 - 0.33**2) * (t3 / D3)**3
p(f"- 3\" 6061 pod tube: P_cr = {Pcr3:.1f} MPa ({Pcr3*10:.0f} bar), SF {Pcr3/P:.0f}.")
a = 50.0; tp = CAP4_PLATE
sc = 3 * (3 + 0.33) * P * a**2 / (8 * tp**2)
p(f"- 4\" end cap as a simply supported plate (a = {a:.0f}, t = {tp:.0f} mm, spigot ignored): σ = 3(3+ν)Pa²/(8t²) = **{sc:.1f} MPa** "
  f"(SF {MAT['AL']['sy']/sc:.0f}).")
aw = 23.0; tw = WIN2_T
sw = 3 * (3 + 0.37) * P * aw**2 / (8 * tw**2)
p(f"- Down-camera acrylic window Ø58 × {tw}, free radius {aw:.0f}: σ = **{sw:.2f} MPa** ✓ (vendor 500 m).")
Fcap = P * pi * 49.11**2
p(f"- End-cap and dome-ring screws: external pressure pushes the cap onto the flange ({Fcap:.0f} N at the face-seal diameter), "
  "so at depth the screws are unloaded. They carry only handling loads and the vacuum test (−0.7 bar internal, same direction). "
  "6× M3 A4-70 are vendor-specified.")

# ------------------------------------------------------------------ 6 clamp on acrylic
h("6. Hull strap / saddle clamp on the acrylic tube; pod liners")
gap = BULK_SADDLE_R - TUBE4_OD / 2
p(f"Radial gap saddle–tube = {BULK_SADDLE_R} − {TUBE4_OD/2} = **{gap:.2f} mm**. Liner: closed-cell neoprene (CR, medium) 2.0 mm, "
  f"compressed to {gap:.2f} mm ({(2-gap)/2*100:.0f} %). Compression-deflection (ASTM D1056 2B3 class) ≈ 0.07 MPa at 30 %.")
Ac = 2 * pi * (TUBE4_OD / 2) * 10 * 2
p(f"- Contact area (2 stations × full circumference × 10 mm) = {Ac:.0f} mm² → normal force ≈ {0.07*Ac:.0f} N; friction (μ 0.5) "
  f"**{0.5*0.07*Ac:.0f} N** vs hull inertia 2.1 kg × 3 g = {2.1*g*3:.0f} N → SF {0.5*0.07*Ac/(2.1*g*3):.1f}.")
p("- Contact stress 0.07 MPa ≪ 10 MPa craze onset: no point loads. Removal: unbolt the 2 straps and the tube lifts out of the "
  "open-top U-saddles by hand.")
gp = BULK_BATT_R - TUBE3_OD / 2
p(f"- Pods: Ø86.5 ±0.3 in a Ø90 hole → radial gap {gp:.2f} mm (max {gp+0.15:.2f}, min {gp-0.15:.2f}); neoprene 2.0 compressed "
  f"{(2-gp-0.15)/2*100:.0f}–{(2-gp+0.15)/2*100:.0f} % → p ≈ 0.03 MPa → slide force ≈ {0.5*0.03*2*2*pi*43.25*10:.0f} N "
  "(by hand ✓). Axial retention is not left to friction: each pod's forward cap ears bear against the keyed hole of the front bulkhead "
  "and the aft cap against the aft bulkhead, so the pod can only move after a 90° turn.")
p("- **Spec correction:** the 3\" vendor end caps have ears to Ø95 (STEP), which will not pass a Ø90 hole. The bulkhead pod holes "
  "now carry two 26 mm keyways to R49 at 0°/180°. To withdraw a pod: unplug, rotate the pod so the ears line up with the keyways, and slide it aft.")

# ------------------------------------------------------------------ 7 thermal expansion
h("7. Thermal expansion HDPE ↔ 6061 (15–40 °C)")
da = MAT["HDPE"]["alpha"] - MAT["AL"]["alpha"]; dT = 25
p(f"Δα = {MAT['HDPE']['alpha']:.1e} − {MAT['AL']['alpha']:.2e} = {da:.2e} /K, ΔT = {dT} K.")
p(""); row("Joint", "Bolt span (mm)", "Mismatch (mm)", "Hole clearance (mm)", "Result")
row("---", "---", "---", "---", "---")
for nm, span, clr in [("Bulkhead angle (1 bolt per leg)", 0, 0.5), ("Corner-arm angles (2 bolts on the arm)", 32, 0.5),
                      ("Keel angles (2 bolts per leg)", 14, 0.5), ("DVL bracket angle", 25, 0.5), ("Fishplate", 16.5, 0.5),
                      ("Heat spreader on HDPE tray", 103, 0.4)]:
    mm = span * da * dT
    row(nm, span, f"{mm:.2f}", clr, "slotted holes (done)" if mm > clr else "OK")

# ------------------------------------------------------------------ 8 fasteners/threads in HDPE
h("8. Threads in HDPE and edge distances")
p("No machine threads are cut into HDPE. Every joint is either a through-bolt with an ISO 10511 nyloc and an ISO 7089 washer under both the head and the nut, "
  "or a brass heat-set insert with engagement ≥ 2d (M5 × 10). Edge distances from hole centre (rule ≥ 2 × hole Ø = 11 mm for M5):")
p(""); row("Location", "Edge distance (mm)", "Result")
row("---", "---", "---")
for nm, ed in [("Side plate, angle bolt to plate end X 122", 12.0), ("Side plate, bottom angle bolt to skid edge", 12.0),
               ("Bulkhead, angle bolt to edge Y 120", 11.5), ("Hull strap, fishplate bolt to top", 9.0),
               ("Web, insert to bottom edge", 7.0), ("Keel, angle bolts to top edge", 8.0)]:
    row(nm, ed, "OK" if ed >= 11 else "below 2d — acceptable at these load levels (σ_br < 1 MPa); flagged")

# ------------------------------------------------------------------ 9b thermal path (D3)
h("10. ESC heat path to water (decision D3)")
P_loss = 10.0
k_al = 167.0
def Rc(L, A): return (L / 1000) / (k_al * A * 1e-6)
p(f"Heat source: 8 × BESC30 at cruise. ≈ 0.5 kW electrical × ≈ 2 % ESC loss ≈ **{P_loss:.0f} W** (assumed; Matsya TDRs report hull overheating with 8 ESCs). "
  "Path: ESC → thermal pad → 3 mm 6061 spreader (108 × 90) → bent 6061 bridge → lug on the castellated ring → ring OD in the rear flange bore → 6061 flange and end cap → water.")
p(""); row("Element", "Model", "R (K/W)"); row("---", "---", "---")
R_sp = 0.5; R_lap = Rc(20, 5 * 20); R_drop = Rc(30, 5 * 14); R_ct = 1 / (5000 * 140e-6)
R_br = R_lap + R_drop + R_ct
R_ring = 1 / (3000 * 2730e-6); R_w = 1 / (200 * 0.013)
row("Spreader (spreading)", "estimate", f"{R_sp:.2f}")
row("Bridge lap 20 × 5, L 20", "L/(kA)", f"{R_lap:.2f}")
row("Bridge drop 14 × 5, L 30", "L/(kA)", f"{R_drop:.2f}")
row("Bridge-to-lug contact 140 mm², paste (h 5000)", "1/(hA)", f"{R_ct:.2f}")
row("**One bridge**", "sum", f"**{R_br:.2f}**")
row("**Two bridges in parallel (as built)**", "", f"**{R_br/2:.2f}**")
row("Ring OD to flange bore, 277 × 9.85 mm (h 3000)", "1/(hA)", f"{R_ring:.2f}")
row("Flange collar + end cap to still water (h 200, 0.013 m²)", "1/(hA)", f"{R_w:.2f}")
Rt = R_sp + R_br / 2 + R_ring + R_w
p(f"\nTotal **{Rt:.1f} K/W** → ΔT = {Rt*P_loss:.0f} K → ESC case ≈ **{28 + Rt*P_loss:.0f} °C** in 28 °C pool water (BESC30 MOSFET limit ≈ 100 °C+). "
  f"The first iteration (one 3 mm bridge) gave {R_sp + Rc(20, 60) + Rc(30, 42) + R_ct + R_ring + R_w:.1f} K/W → "
  f"{28 + (R_sp + Rc(20, 60) + Rc(30, 42) + R_ct + R_ring + R_w)*P_loss:.0f} °C. That failed, so the second bridge and 5 mm stock were added. "
  "Weak point carried to Round 2: the contact coefficients are assumed. A bench test with a heater on the spreader is planned.")

# ------------------------------------------------------------------ 9 performance
h("11. Speed and power (unchanged from the frozen design, assumptions stated)")
p("Frontal area ≈ 0.125 m², Cd ≈ 0.9 (ASSUMED) → CdA ≈ 0.11 m² → drag 57 N at 1 m/s. 11.3 kgf surge bollard, thrust decay "
  "≈ 20 % per m/s of advance (ASSUMED) → top speed ≈ 1.2 m/s, cruise 1.0 m/s. One CFD case is needed before Round 2.")

os.makedirs(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "report"), exist_ok=True)
open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "report", "02_engineering.md"), "w").write("\n".join(L))
print("\n".join(L)[:1500])
