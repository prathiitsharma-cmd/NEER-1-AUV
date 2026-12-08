# NEER-1 — Mass properties vs budget

Computed from the CAD by `cad/massprops.py`. Fresh water 1000 kg/m³ (the budget's basis). Vendor parts use whichever is heavier: published mass or STEP volume × density. Sealed housings displace their outer envelope; parts inside them add mass only.

| Quantity | Budget (frozen spec) | CAD | Δ | Within tolerance? |
|---|---|---|---|---|
| Mass (kg) | 15.55 | **15.776** | +1.5 % | yes |
| Displaced volume (L) | 16.14 | **16.673** | +3.3 % | yes |
| Net buoyancy (kg) | +0.6 | **+0.897** | +0.297 kg | target ≥ +0.5 |
| CG (mm) | (10, 0, -22) | **[11.6, -0.1, -13.8]** | [1.6, -0.1, 8.2] | no (>3 mm) |
| CB (mm) | (12, 0, 22) | **[13.5, -0.4, 27.2]** | [1.5, -0.4, 5.2] | no (>3 mm) |
| BG (mm) | 44 | **41.1** | -2.9 | — |

Pool water at 28 °C (996 kg/m³): net **+0.830 kg**. Sea water (1025 kg/m³): **+1.314 kg**.

**Allowance not in the CAD:** internal wiring and connectors (power leads, signal looms, USB, heat-shrink) ≈ 0.15 kg inside the hull. With it: net **+0.747 kg** fresh / **+0.680 kg** pool — still ≥ +0.5 kg in fresh water.

## Causes of the deviation and the trim applied

1. **Fasteners are real.** Every joint is modelled: about 300 screws, nuts, washers and inserts, 0.80 kg against the 0.51 kg budget line (which also covered external cables).
2. **Frame hardware.** The 6061 joint angles, fishplates and the 16 mm thruster webs, which the frozen spec did not have, add about 0.4 kg.
3. **Pod tube mass.** The 3" tubes are 0.598 kg each (STEP) against 0.530 kg (datasheet). See Stage 1 §2.
4. **Electronics internals lighter than budget.** Jetson modelled at the NVIDIA envelope; internal wiring is carried as the allowance above.

**Trim:** the first complete CAD gave +0.425 kg (fresh). Changes since: (1) one SS316 plate pair (0.40 kg air, −0.35 kg in water) removed and kept as a trim kit; (2) the middle foam block bridges the hull-strap gaps above Z 112 (+0.33 L foam, +0.24 kg lift); (3) the remaining 4 plates at X 38 / 78; (4) model corrections between iterations (cable sleeve model, no double-counted vendor leads). Result: the figures above. The slot is full with 4 plates, so sea-water operation (+1.31 kg net) needs added keel ballast; that is outside Round 1.

Fore-aft trim: CB − CG = +1.9 mm in X over BG 41.1 mm → static pitch +2.6° (nose up if positive). Holding level needs 0.29 N·m, 3.4 % of the vertical thrusters' 8.6 N·m pitch authority. With 4 plates fitted the ballast slot leaves only ≈0.2 mm of CG travel, so it is not a pitch trim. Passive levelling, if wanted: ≈142 g of stainless washers on the keel-nose insert (X 222), costing 0.12 kg of net buoyancy.


Righting moment at 10° heel: W·BG·sin10° = 155 N × 0.0411 m × 0.174 = **1.10 N·m** (budget 1.2 N·m). Vectored thrust plane Z −24 vs CG Z -13.8: offset 10.2 mm → surge pitch moment at 11.3 kgf = 1.13 N·m (≈ 18% of the full righting capacity; trimmed by the verticals' pitch authority of 8.6 N·m).

## Mass by group

| Group | Mass (kg) | Displaced (L) |
|---|---|---|
| FRAME | 2.548 | 2.539 |
| FASTENERS | 0.795 | 0.098 |
| SENSORS | 0.810 | 0.403 |
| HULL | 1.518 | 0.104 |
| PODS | 4.439 | 0.032 |
| THRUSTERS | 2.752 | 1.504 |
| ELECTRONICS | 0.545 | 0.000 |
| FOAM_BALLAST | 2.291 | 5.072 |
| CABLES | 0.080 | 0.014 |
| ENVELOPE | 0.000 | 6.908 |

## Heaviest 40 items

| Item | Mass (g) | Displaced (cm³) | Centroid (mm) | Mass source |
|---|---|---|---|---|
| BATTERY_P | 1200.0 | 0.0 | [0.0, 60.0, -95.0] | ESTIMATED (spec 1.2 kg; vendor page mass to be confirmed) |
| BATTERY_S | 1200.0 | 0.0 | [0.0, -60.0, -95.0] | ESTIMATED (spec 1.2 kg; vendor page mass to be confirmed) |
| HULL_TUBE | 746.0 | 0.0 | [20.0, -0.0, 38.1] | WTE datasheet C.6 |
| FOAM_MID | 713.9 | 2478.7 | [0.0, 0.0, 122.0] | FOAM 0.288 g/cm3 |
| SIDE_PLATE_P | 656.0 | 690.53 | [-0.5, 125.0, 16.0] | HDPE 0.95 g/cm3 |
| SIDE_PLATE_S | 656.0 | 690.53 | [-0.5, -125.0, 16.0] | HDPE 0.95 g/cm3 |
| POD_P_TUBE | 598.2 | 0.0 | [-0.0, 60.0, -94.9] | STEP 221.5 cm3 x 2.70 (datasheet 530 g; heavier used) |
| POD_S_TUBE | 598.2 | 0.0 | [-0.0, -60.0, -94.9] | STEP 221.5 cm3 x 2.70 (datasheet 530 g; heavier used) |
| FOAM_AFT | 347.8 | 1207.46 | [-155.0, 0.0, 121.3] | FOAM 0.288 g/cm3 |
| FOAM_FWD | 347.8 | 1207.46 | [155.0, 0.0, 121.3] | FOAM 0.288 g/cm3 |
| T200_FL__T200_BODY | 298.7 | 163.24 | [176.1, 160.9, -23.5] | Blue Robotics T200 page: 344 g air / 156 g water (with 1 m cable) |
| T200_RR__T200_BODY | 298.7 | 163.24 | [-176.1, -160.9, -23.5] | Blue Robotics T200 page: 344 g air / 156 g water (with 1 m cable) |
| T200_VFL__T200_BODY | 298.7 | 163.24 | [55.0, 194.5, 67.8] | Blue Robotics T200 page: 344 g air / 156 g water (with 1 m cable) |
| T200_VRR__T200_BODY | 298.7 | 163.24 | [-55.0, -194.5, 67.8] | Blue Robotics T200 page: 344 g air / 156 g water (with 1 m cable) |
| BULKHEAD_AFT | 251.8 | 265.01 | [-90.0, 0.0, -36.3] | HDPE 0.95 g/cm3 |
| BULKHEAD_FWD | 250.9 | 264.06 | [90.0, 0.0, -36.3] | HDPE 0.95 g/cm3 |
| BALLAST_P_38.0 | 197.6 | 24.73 | [38.0, 138.0, -125.0] | SS316 7.99 g/cm3 |
| BALLAST_P_78.0 | 197.6 | 24.73 | [78.0, 138.0, -125.0] | SS316 7.99 g/cm3 |
| BALLAST_S_38.0 | 197.6 | 24.73 | [38.0, -138.0, -125.0] | SS316 7.99 g/cm3 |
| BALLAST_S_78.0 | 197.6 | 24.73 | [78.0, -138.0, -125.0] | SS316 7.99 g/cm3 |
| ENDCAP4_18H | 196.0 | 0.0 | [-139.8, 0.0, 37.6] | WTE datasheet C.6 |
| T200_FR_s5 | 194.3 | 106.17 | [182.1, -154.9, -23.2] | Blue Robotics T200 page: 344 g air / 156 g water (with 1 m cable) |
| T200_RL_s5 | 194.3 | 106.17 | [-182.1, 154.9, -23.2] | Blue Robotics T200 page: 344 g air / 156 g water (with 1 m cable) |
| T200_VFR_s5 | 194.3 | 106.17 | [55.0, -194.2, 76.3] | Blue Robotics T200 page: 344 g air / 156 g water (with 1 m cable) |
| T200_VRL_s5 | 194.3 | 106.17 | [-55.0, 194.2, 76.3] | Blue Robotics T200 page: 344 g air / 156 g water (with 1 m cable) |
| DVL_A50__PEEK | 143.3 | 54.79 | [180.0, 39.7, -127.0] | Water Linked: 170 g air / 105 g water |
| TRAY | 120.8 | 0.0 | [26.4, 0.0, 16.5] | HDPE 0.95 g/cm3 |
| FLANGE4_FWD | 107.0 | 0.0 | [168.3, -0.0, 38.2] | WTE datasheet C.6 |
| FLANGE4_AFT | 107.0 | 0.0 | [-128.3, 0.0, 38.2] | WTE datasheet C.6 |
| KEEL | 103.8 | 109.29 | [160.7, 0.0, -80.7] | HDPE 0.95 g/cm3 |
| POD_P_CAP_FWD | 102.0 | 0.0 | [130.7, 60.0, -95.0] | WTE datasheet C.6 |
| POD_S_CAP_FWD | 102.0 | 0.0 | [130.7, -60.0, -95.0] | WTE datasheet C.6 |
| POD_P_CAP_AFT | 97.0 | 0.0 | [-130.7, 60.0, -95.0] | WTE datasheet C.6 |
| POD_S_CAP_AFT | 97.0 | 0.0 | [-130.7, -60.0, -95.0] | WTE datasheet C.6 |
| T200_FR_s0 | 95.3 | 52.09 | [167.0, -170.0, -24.1] | Blue Robotics T200 page: 344 g air / 156 g water (with 1 m cable) |
| T200_RL_s0 | 95.3 | 52.09 | [-167.0, 170.0, -24.1] | Blue Robotics T200 page: 344 g air / 156 g water (with 1 m cable) |
| T200_VFR_s0 | 95.3 | 52.09 | [55.0, -195.1, 55.0] | Blue Robotics T200 page: 344 g air / 156 g water (with 1 m cable) |
| T200_VRL_s0 | 95.3 | 52.09 | [-55.0, 195.1, 55.0] | Blue Robotics T200 page: 344 g air / 156 g water (with 1 m cable) |
| LUMEN_P__ANOD | 92.2 | 53.12 | [190.3, 160.6, 63.5] | Blue Robotics Lumen: 118 g air / 50 g water |
| LUMEN_S__ANOD | 92.2 | 53.12 | [190.3, -160.6, 64.5] | Blue Robotics Lumen: 118 g air / 50 g water |