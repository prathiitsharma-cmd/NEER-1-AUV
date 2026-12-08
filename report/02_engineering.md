# NEER-1 — Engineering calculations (Round 1)

All loads per brief §5. Thruster peak 5.25 kgf = 51.5 N at 16 V, ×2 dynamic factor → **F_T = 103 N**. Vehicle mass for handling/drop = CAD mass after trim (see 03_mass_properties.md), rounded up to 16 kg.

Material data used:
- PE-HD sheet (Röchling PE 500 / Simona PE-HD): σy 20–25 MPa, E 0.8–1.0 GPa, α 1.5–2.0e-4 /K; sustained design ≤ 5 MPa
- 6061-T6: σy 276 MPa, E 68.9 GPa, α 23.6e-6 /K (ASM)
- A4-70 (SS316) bolts: proof 450 MPa (ISO 3506-1)
- Cast acrylic: E 3.0 GPa, ν 0.37; long-term crazing onset ≈10 MPa
- R-3318: compressive 6.6 MPa, 288 kg/m³

## 1. Thruster mounts (duct-pad mounting, decision D1)

**1a. Vectored T200 under the HDPE corner arm (pad up).** The thrust line is horizontal through the thruster axis, which sits T200_PAD = 49.0 mm below the pad plane, so the pad sees F_T in shear plus a moment M = F_T·e.
- M = 103 N × 49 mm = **5.05 N·m**
- Pad screws: moment couple across the 19 mm M3 spacing → tension per M3 = 5047/19/2 = **133 N**. Preload at the vendor torque (1.0 N·m): F_p ≈ T/(0.2·d) = 1.0/(0.2·0.003) = **1667 N** ≫ 133 N, so the joint does not open. Shear per screw (5 screws) = 21 N.
- Arm bending at the root next to the side-plate angles: effective width b = 60, t = 10 → Z = b·t²/6 = 1000 mm³ → σ = 5.05 MPa peak (2×), **2.52 MPa** at 1× sustained. SF on yield = 4.0; sustained 2.52 ≤ 5 MPa creep limit ✓. The 6061 angle on top (25×25×3) is ignored (conservative).
**1b. Vertical T200 on the 16 mm HDPE web (pad inboard).** Thrust is vertical, offset from the web mid-plane by e = 49 + 8 = 57 mm.
- M = 5.87 N·m. Web section 44 × 16 → Z = 1877 mm³ → σ = **3.13 MPa** peak (SF 6.4).
- Web-to-side-plate M5 inserts at Z 37 / 110 (73 apart): bolt tension from M = 80 N, shear 52 N per bolt. M5 brass heat-set insert pull-out in HDPE ≈ 600 N (Ruthex/CNC Kitchen test data, PE: use 50 % of PLA value) → SF ≈ 7.
**1c. Side-plate stiffness under sway.** One corner thruster's Y component ×2 = 72.8 N applied at the arm angles, cantilevered 72 mm beyond the bulkhead (X 95 → 167) on the wing section 104 × 10: σ = 3.03 MPa, δ = F·L³/(3EI) = **1.16 mm** (2×) → 0.58 mm at full thrust → thrust-vector error ≈ 0.46°. Acceptable.

## 2. Handling: lift by two handle slots, 3 g shock

F = 16.0 × 9.81 × 3 = **471 N**, shared by two slots → 235 N per slot.
- Ligament above the slot: depth 21 mm, span 50 mm, fixed-fixed under UDL: M = wL²/12 = 981 N·mm, Z = 735 mm³ → σ = **1.33 MPa** (SF 15).
- Tear-out shear: τ = 235/(2·21·10) = **0.56 MPa** ✓.
- Load path to the bulkheads: 16 M5 bolts in HDPE bearing → σ_br = 29/(5·10) = **0.59 MPa** ✓.

## 3. Bench drop 0.3 m onto the skids

KE = m·g·h = **47.1 J**. Skids = side-plate bottom edges, A = 2 × 244 × 10 = 4880 mm². Rigid floor; the plates act as axial springs k = E·A/L = 15519 N/mm → δ = √(2KE/k) = 2.46 mm, F_peak = **38.2 kN**, σ = 7.8 MPa (SF 2.6). Peak deceleration 244 g — an upper bound; liners and plate flexure lower it substantially in practice.
- Acrylic hull on its two neoprene-lined saddles: 5.0 kN over ≈ 2 × 10 × 90 mm² → p = **2.8 MPa** < 10.0 MPa craze onset (one-off event).

## 4. Foam buoyancy on the retention rods

Foam 4.89 L (CAD) → net lift (1 − 0.288)·4.89·g = **34.2 N** on 4 PA6 Ø8 rods, each in double shear at the side plates.
- Shear per plane τ = 4.3/(π·4²) = **0.085 MPa** ✓.
- Rod bending (simply supported over 238 mm, UDL 8.5 N): M = 254 N·mm, σ = M/(πd³/32) = **5.1 MPa** vs PA6 (wet) σy ≈ 40 MPa ✓.
- Foam bearing on rod: 8.5/(8·238) = 0.0045 MPa ≪ 6.6 MPa ✓.

## 5. Pressure at 10 m (0.98 bar)

P = ρgh = 1000 × 9.81 × 10 = **98.1 kPa = 0.981 bar**.
- 4" acrylic tube, long-tube elastic buckling P_cr = 2E/(1−ν²)·(t/D)³ with t = 6.35, D_mean = 107.95: **P_cr = 1.415 MPa = 14.1 bar → SF 14.4** (before end-flange stiffening; vendor rating 100 m).
- Hoop stress σ = P·r_o/t = 0.88 MPa compressive ≪ 10 MPa craze ✓.
- 3" 6061 pod tube: P_cr = 14.4 MPa (144 bar), SF 147.
- 4" end cap as a simply supported plate (a = 50, t = 6 mm, spigot ignored): σ = 3(3+ν)Pa²/(8t²) = **8.5 MPa** (SF 32).
- Down-camera acrylic window Ø58 × 6.35, free radius 23: σ = **1.63 MPa** ✓ (vendor 500 m).
- End-cap and dome-ring screws: external pressure pushes the cap onto the flange (743 N at the face-seal diameter), so at depth the screws are unloaded. They carry only handling loads and the vacuum test (−0.7 bar internal, same direction). 6× M3 A4-70 are vendor-specified.

## 6. Hull strap / saddle clamp on the acrylic tube; pod liners

Radial gap saddle–tube = 58.5 − 57.15 = **1.35 mm**. Liner: closed-cell neoprene (CR, medium) 2.0 mm, compressed to 1.35 mm (32 %). Compression-deflection (ASTM D1056 2B3 class) ≈ 0.07 MPa at 30 %.
- Contact area (2 stations × full circumference × 10 mm) = 7182 mm² → normal force ≈ 503 N; friction (μ 0.5) **251 N** vs hull inertia 2.1 kg × 3 g = 62 N → SF 4.1.
- Contact stress 0.07 MPa ≪ 10 MPa craze onset: no point loads. Removal: unbolt the 2 straps and the tube lifts out of the open-top U-saddles by hand.
- Pods: Ø86.5 ±0.3 in a Ø90 hole → radial gap 1.75 mm (max 1.90, min 1.60); neoprene 2.0 compressed 5–20 % → p ≈ 0.03 MPa → slide force ≈ 82 N (by hand ✓). Axial retention is not left to friction: each pod's forward cap ears bear against the keyed hole of the front bulkhead and the aft cap against the aft bulkhead, so the pod can only move after a 90° turn.
- **Spec correction:** the 3" vendor end caps have ears to Ø95 (STEP), which will not pass a Ø90 hole. The bulkhead pod holes now carry two 26 mm keyways to R49 at 0°/180°. To withdraw a pod: unplug, rotate the pod so the ears line up with the keyways, and slide it aft.

## 7. Thermal expansion HDPE ↔ 6061 (15–40 °C)

Δα = 1.8e-04 − 2.36e-05 = 1.56e-04 /K, ΔT = 25 K.

| Joint | Bolt span (mm) | Mismatch (mm) | Hole clearance (mm) | Result |
| --- | --- | --- | --- | --- |
| Bulkhead angle (1 bolt per leg) | 0 | 0.00 | 0.5 | OK |
| Corner-arm angles (2 bolts on the arm) | 32 | 0.13 | 0.5 | OK |
| Keel angles (2 bolts per leg) | 14 | 0.05 | 0.5 | OK |
| DVL bracket angle | 25 | 0.10 | 0.5 | OK |
| Fishplate | 16.5 | 0.06 | 0.5 | OK |
| Heat spreader on HDPE tray | 103 | 0.40 | 0.4 | slotted holes (done) |

## 8. Threads in HDPE and edge distances

No machine threads are cut into HDPE. Every joint is either a through-bolt with an ISO 10511 nyloc and an ISO 7089 washer under both the head and the nut, or a brass heat-set insert with engagement ≥ 2d (M5 × 10). Edge distances from hole centre (rule ≥ 2 × hole Ø = 11 mm for M5):

| Location | Edge distance (mm) | Result |
| --- | --- | --- |
| Side plate, angle bolt to plate end X 122 | 12.0 | OK |
| Side plate, bottom angle bolt to skid edge | 12.0 | OK |
| Bulkhead, angle bolt to edge Y 120 | 11.5 | OK |
| Hull strap, fishplate bolt to top | 9.0 | below 2d — acceptable at these load levels (σ_br < 1 MPa); flagged |
| Web, insert to bottom edge | 7.0 | below 2d — acceptable at these load levels (σ_br < 1 MPa); flagged |
| Keel, angle bolts to top edge | 8.0 | below 2d — acceptable at these load levels (σ_br < 1 MPa); flagged |

## 10. ESC heat path to water (decision D3)

Heat source: 8 × BESC30 at cruise. ≈ 0.5 kW electrical × ≈ 2 % ESC loss ≈ **10 W** (assumed; Matsya TDRs report hull overheating with 8 ESCs). Path: ESC → thermal pad → 3 mm 6061 spreader (108 × 90) → bent 6061 bridge → lug on the castellated ring → ring OD in the rear flange bore → 6061 flange and end cap → water.

| Element | Model | R (K/W) |
| --- | --- | --- |
| Spreader (spreading) | estimate | 0.50 |
| Bridge lap 20 × 5, L 20 | L/(kA) | 1.20 |
| Bridge drop 14 × 5, L 30 | L/(kA) | 2.57 |
| Bridge-to-lug contact 140 mm², paste (h 5000) | 1/(hA) | 1.43 |
| **One bridge** | sum | **5.19** |
| **Two bridges in parallel (as built)** |  | **2.60** |
| Ring OD to flange bore, 277 × 9.85 mm (h 3000) | 1/(hA) | 0.12 |
| Flange collar + end cap to still water (h 200, 0.013 m²) | 1/(hA) | 0.38 |

Total **3.6 K/W** → ΔT = 36 K → ESC case ≈ **64 °C** in 28 °C pool water (BESC30 MOSFET limit ≈ 100 °C+). The first iteration (one 3 mm bridge) gave 8.7 K/W → 115 °C. That failed, so the second bridge and 5 mm stock were added. Weak point carried to Round 2: the contact coefficients are assumed. A bench test with a heater on the spreader is planned.

## 11. Speed and power (unchanged from the frozen design, assumptions stated)

Frontal area ≈ 0.125 m², Cd ≈ 0.9 (ASSUMED) → CdA ≈ 0.11 m² → drag 57 N at 1 m/s. 11.3 kgf surge bollard, thrust decay ≈ 20 % per m/s of advance (ASSUMED) → top speed ≈ 1.2 m/s, cruise 1.0 m/s. One CFD case is needed before Round 2.