# NEER-1 — Tolerances and fits

## General tolerances

| Process | Standard | Applies to |
|---|---|---|
| Machined metal (6061 angles, fishplates, spreader, ring, hanger, ballast) | ISO 2768-m | ±0.1 (≤6), ±0.2 (≤120), ±0.3 (≤400) |
| CNC-routed / waterjet HDPE | ISO 2768-c | ±0.3 (≤30), ±0.5 (≤120), ±0.8 (≤400) |
| Foam blocks (CNC) | brief | ±0.5, with 1 mm clearance to the side plates (block Y ±119 vs plates at ±120) |
| Vendor interfaces (O-ring glands, flange-to-tube, end caps, T200 pad) | vendor | taken from the vendor STEP and never modified |

Inside corners on every routed profile are ≥ R3 (6 mm cutter). Window and keyway corners are R8 or R3. Outer corners are R8.

## Fit table

| Interface | Nominal | Tolerances | Clearance min / max | Fit and check |
|---|---|---|---|---|
| Screw clearance holes M3 / M4 / M5 / M6 | 3.4 / 4.5 / 5.5 / 6.6 | ISO 273 medium, H13 | 0.4 / 0.5 / 0.5 / 0.6 nominal | Clearance |
| Hull Ø114.3 ±0.4 (vendor) in saddle R58.5 ±0.3 (Ø117.0) | radial gap 1.35 | tube ±0.2 r, saddle ±0.3 r | 0.85 / 1.85 radial | Clearance + 2.0 mm closed-cell neoprene liner (compressed 7.5–57 %, 32 % nominal; contact pressure ≈ 0.07 MPa nominal). No point loads; the tube lifts out of the open-top U once the straps are off. |
| Pod Ø86.5 ±0.3 in Ø90 ±0.5 hole | radial gap 1.75 | — | 1.35 / 2.15 radial | 2.0 mm neoprene, 0–32 % compression. Slides by hand (≈ 80 N). Axial location by the cap ears in the keyways. |
| 3" cap ears (Ø95 over ears, 22 wide at r44) in keyway R49 × 26 | 2.0 radial, 4 width | ±0.5 | ≥ 1.5 | Clearance; withdraw the pod after a 90° turn |
| Down-cam tube Ø58 in clamp saddle R30.5 | 1.5 radial | ±0.3 | 1.2 / 1.8 | 1.5 mm neoprene liner |
| Lumen body Ø31.97 in clamp R16.5 | 0.5 radial | ±0.3 | 0.2 / 0.8 | 0.5 mm EPDM tape; clamp bolts M4 |
| T200 pad to mount plate | flat-on-flat | vendor | 0 | 4× M3 × 16 + 1× M6 × 20 into vendor brass inserts (M3 6 deep, M6 8 deep); engagement M3 = 4.0 (1.3d), M6 = 5.0 (0.8d into a brass insert with a Ø11.5 knurl). Vendor torque 0.5–1.3 / 3–5 N·m |
| Heat-set inserts M5 × 10 in HDPE | bore Ø6.3 | +0.1 / 0 | interference 0.1 on the knurl | Hot-pressed, engagement 10 = 2d |
| Heat-set inserts M4 × 8 in HDPE (light clamps) | bore Ø5.5 | +0.1 / 0 | interference on the knurl | Hot-pressed, engagement 8 = 2d |
| Heat spreader on HDPE tray (Al vs HDPE expansion) | span 103 | — | needs 0.46 mm at ΔT 25 K | Outer holes slotted 3.4 × 4.4 along X |
| Ballast rail | slot 6.0 wide, X 0–100 | +0.2 / 0 | M5 clearance 1.0 | Plates (38 long) at X 38 / 78 nearly fill the slot: travel −19/+2 mm (aft), −2/+3 mm (fwd). The slot locates the plates; it is not a pitch trim (see 03) |
| Foam blocks between side plates | 238 in a 240 gap | ±0.5 | 1.0 / 2.0 total | Clearance |
| Foam rod Ø8 in Ø8.6 holes | 0.3 radial | — | 0.3 | Clearance |
| Moving/removable parts | — | — | ≥ 2 mm | Pods in bulkheads, hull in saddles, tray in hull bore (Ø101.6 vs tray ±42.5 at the chord). See 04 for the measured gaps. |
| Thruster duct to blade tip | vendor | — | vendor | Untouched (vendor STEP) |

## Manufacturing: what the DXF covers

Each DXF is the through-profile of one plate (layer CUT_OUTLINE = outer contour, CUT_INNER = every through hole and window), cut by waterjet or CNC router from sheet of the stated thickness. Twelve of the 16 plates are finished by that cut alone. The four below need a second operation, and their part STEP (`out/parts_step/`) is the finished part:

| Part | Second operation |
|---|---|
| DVL_BRACKET | 4 × counterbore Ø6.5 × 3 deep on the top face for the DVL M3 heads |
| DCAM_CLAMP_BLOCK, DCAM_CLAMP_CAP | 2 × Ø5.5 cross holes in the plate plane (along Y, at X = 146.5 / 213.5, 10 mm from the face) for the M5 × 90 through-bolts; drill block and cap clamped together |
| LIGHT_CLAMP_LOWER (handed: `_P` and `_S`) | 2 × Ø5.5 vertical insert bores (M4 clamp bolts); 2 × Ø5.5 × 10 insert bores into the side-plate face; pocket 25 × 8 × 14 deep on the aft face over the corner-arm pad-screw heads. P and S are mirror images: one DXF, pocket milled on opposite faces |
| LIGHT_CLAMP_CAP | 2 × Ø4.5 vertical clearance holes for the M4 clamp bolts; drill with the lower block |

The thermal ring, heat spreader, angles, ballast plates, foam blocks, foam rods and the cut-down 2" tube are not sheet parts; their STEPs are the drawings.

## Thermal expansion checks

The HDPE↔6061 checks are in 02_engineering.md §7. Only the heat spreader exceeds its hole clearance, and it is slotted.
