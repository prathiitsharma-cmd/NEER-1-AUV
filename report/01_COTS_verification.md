# NEER — Stage 1: COTS verification

AUV-IITB CAD Design Challenge 2026, Round 1. Prepared Sat 14 Nov 2026 (IST). Coordinates: origin = envelope centre, X forward, Y port, Z up, mm.

## 0. Summary

- **Sourcing.** Every Blue Robotics part, plus the Water Linked DVL A50 (Blue Robotics resale file BR-101756), was downloaded as the vendor's official STEP from `cad.bluerobotics.com`. That is 33 files. `vendor/MANIFEST.tsv` lists the URL and SHA-256 of each. No third-party remodels were used.
- **Datasheet.** The WTE datasheet is now **Rev C.6 (Nov 2026)**. The Rev C.5 URL cited in the spec returns 404. All enclosure figures below come from C.6 and from the STEP files.
- **Not obtainable from here.**
  - The Jetson Orin Nano dev kit STEP is behind NVIDIA's login wall, so you need to download it.
  - The flight controller isn't chosen yet.
  - The Hitec HS-5055MG servo and the XT90 connector still need manufacturer drawings.
- **Spec conflicts.** Four findings break or force a change to the frozen design (§1). Seven dimensional corrections need no design decision (§2).

## 1. Blocking findings (decided 14 Nov 2026, see §6)

### 1.1 The T200 mounting interface in the frozen design does not exist

- **Vendor geometry.** The vendor page reads: 4× M3×0.5 (6 mm deep), M3 spacing 19 mm, 1× M6×1.0 (8 mm deep), torque 0.5–1.3 N·m for M3 and 3–5 N·m for M6. The STEP puts these as brass inserts in a **flat pad on the outside of the duct**:
  - pad plane 49.0 mm from the thruster axis
  - pad 38.3 mm (axial) × 27.7 mm
  - 4 M3 inserts on a Ø19 circle, so diagonal pairs are 19 mm apart
  - M6 at the pattern centre
- **The design.** The frozen design and the viewer screw each thruster *axially through the motor-base end face*. On the real part that end is the nose cone (STEP solid s11), which has no mounting holes.
- **Consequence.** The corner hangers and the sponson-deck 3-spoke hubs cannot carry the thrusters as drawn.
- **Minimum change I propose:**
  - Keep every thruster centre and axis exactly as specified. Thrust allocation, CG/CB work and the envelope all stay valid.
  - Redesign only the brackets so they land on the duct pad, with screws perpendicular to the thruster axis.
  - **Vectored (FL/FR/RL/RR).** The pad faces inboard along the vehicle diagonal. A vertical 10 mm HDPE hanger plate sits parallel to the thruster axis, with its face 49.0 mm inboard of the axis. It takes 4× M3 + 1× M6 into the pad, and its top end bolts to the side-plate upper wing through the knuckle block.
  - **Vertical (VFL/VFR/VRL/VRR).** The pad faces inboard (pad face at |Y| = 146). A 10 mm HDPE web hangs from each sponson deck at |Y| 136–146. The 3-spoke hubs go away, which leaves the duct inflow completely open.
  - Clearances and stresses are re-checked in Stage 2.

### 1.2 Rear end-cap hole pattern differs from the penetrator map

The vendor 18-hole cap (BR-102993-003, STEP WTE4-M-END-CAP-18-HOLE-R2) has:

- **Inner group: 7 through holes** (Ø10.2, take a WetLink nut inside). One is at the centre and 6 are on r = 19.45 mm at 0/60/…/300°.
- **Outer group: 11 holes threaded M10×1.5**, on r ≈ 37.5 mm at 15, 45, 75, 105, 135, 165, 195, 225, 270, 315 and 345°. One hole is missing at 255/285°, and the 270° hole sits at r = 37.05.

The spec map (12 holes at r = 40 plus 6 at r = 20) cannot be drilled into this cap. `img/rear_cap_map.png` shows the proposed reassignment, symmetric port/starboard with 17 holes used and 1 spare:

| Hole | Device | Hole | Device |
|---|---|---|---|
| O105 | VFL | O75 | VFR |
| O135 | VRL | O45 | VRR |
| O165 | FL | O15 | FR |
| O195 | RL | O345 | RR |
| O225 | Battery P | O315 | Battery S |
| I180 | Light P | I0 | Light S |
| I240 | DVL | I300 | Down-camera |
| I120 | Vent | I60 | Kill switch |
| C | Bar30 | O270 | Spare (blank) |

- **Outer group (threaded, no nut).** Thrusters and batteries go here. These are the stiffest cables, and the thrusters come with an M10-6.5mm-LC penetrator pre-installed.
- **Inner group (through, nut inside).** Everything else.

### 1.3 The ESC thermal bridge has nowhere to land on the end cap

- **Inside face of the cap.** It is a Ø88.2 spigot carrying 7 WetLink nuts (each Ø18 envelope, on a 19.45 mm pitch) and 11 threaded penetrator tails. No flat patch of 20 × 40 mm exists, so the spec's bridge block (20 × 40 × 7 at hull-local z ≈ −27) lands on the I240/I300 nuts.
- **Minimum change I propose.** Clamp the bridge into the **rear flange bore** (6061, Ø88.5, about 20 mm of free length between the piston end and the cap spigot). Use a split aluminium ring with about 2,700 mm² of contact.
- **Effect on the thermal path.** The path stays all-aluminium to the water: the flange collar is wetted and the flange face bears on the cap. The tray, flange and cap still come out of the hull as one unit.

### 1.4 Down-camera pod: a 60 mm tube means machining a locking tube

- **Vendor tube.** All 2" tubes are now locking tubes. BR-100230-101 Rev B is 100 mm long, with an end counterbore and Ø4.2 cord holes at each end.
- **Cutting to 60 mm.** This removes the locking features at the cut end, so they would have to be re-machined to the vendor profile (lathe counterbore plus a cross-drilled cord hole).
- **Keeping the 100 mm stock tube.** This puts the top cap face at Z ≈ −21 and the penetrator at about +5. That clashes with the front flange and hull underside, which are at Z ≈ −3 at Y = −40.
- **Pod stack measured from the STEPs:**
  - window (acrylic blank BR-100094, 6.35 thick)
  - flange BR-100276-998, collar 7.65 proud
  - tube
  - integral flange-cap BR-100276-002 (2× M10), collar 7.65 proud
- **With 60 mm (recommended).** Window at Z −143 puts the top face at Z −61.4 and the penetrator top at about −35. That leaves about 30 mm of cable bend room.
- **Bonus from the 2-hole cap.** The second hole takes a vent plug, so this pod can be vacuum-tested like the others. The spec had no vent here.

## 2. Corrections applied without a design decision

| Item | Spec | Vendor (source) | Effect |
|---|---|---|---|
| 4" flange collar proud of tube end | 7.9 | **7.65** (BR-101040 RevC STEP: tube shoulder at 19.35 of 27.0) | Rear cap outer face moves from X −147.9 to **−143.65**; front flange face to **+177.65** |
| 4" end cap | 10 mm fully outside the flange | **6 mm plate + 4 mm Ø88.2 spigot inside the flange bore** | Rear stack 4.25 mm shorter |
| 4" dome (BR-100495, kept: 81 g, 500 msw) | Retaining ring 8 mm; tip X ≈ 233 | Ring 6.69 thick, Ø118.4 over its ears; dome 49.3 above the flange face, so **tip X = 226.95** | Envelope gains 6 mm at the front |
| Dome optical centre | Lens at about X 184–196 (viewer) | Inner sphere R43.5 centred **2.05 mm ahead of the flange face, at X = 179.70** | Forward camera entrance pupil goes at X 179.7, otherwise FOV distortion. The tilt axis should pass through it. |
| Battery 4S 18 Ah | Ø74.5 × 146 | **Ø75.0 × 141.0** (vendor STEP) | 2.0 mm radial clearance in the Ø79 bore. Free length between pistons is 201 mm. |
| 3" Al tube BR-106278-240 mass | 530 g (datasheet) | **598 g** (STEP volume 221.5 cm³ × 2.70). The older BR-100611 RevC gives 559 g. | **Net buoyancy drops by 0.136 kg, from +0.60 to about +0.46 kg, below the 0.5 kg bonus.** Stage 3 restores it by trim (about 0.19 L more foam, or about 160 g less ballast). Weigh a real tube when bought. |
| SS316 trim plate 38 × 15 × 42 | 200 g | 23.94 cm³ × 7.99 = **191 g** | 6 plates give 1.148 kg, not 1.20. Proposed size 38 × 15 × 44 gives 200.4 g. |
| T200 envelope | Ø100 × 113 | STEP: 113.42 long, duct Ø96.6, pad at 49.0 | Slightly smaller. No clash risk added. |

**Mass policy for Stage 3.** For each vendor part, use whichever is heavier: the published mass or STEP volume × density. Heavier is the conservative side for the buoyancy margin. The checks so far:

| Part | Published | STEP × density |
|---|---|---|
| 4" flange | 107 g | 104.5 g |
| 3" flange | 81 g | 78.9 g |
| 3" cap | 97–102 g | 96.6 / 101.9 g |
| Dome + ring | 81 g | 83.2 g |
| 4" 18-hole cap | 196 g | 172.5 g |
| 2" tube | 75 g | 74.2 g |

## 3. COTS verification table

All interface dimensions were measured from the official STEP with OpenCascade (build123d 0.13). In the Status column, ✓ means the STEP, the datasheet and the spec agree. ✗ means a correction from §1 or §2 applies.

| Part | Qty | Official file (revision) | Interfaces verified from STEP | Status |
|---|---|---|---|---|
| T200 thruster with M10-6.5mm-LC penetrator (BR-100545 / BR-100228) | 8 | T200.STEP (rev 14 Jan 2025: M6 insert added) | L 113.42; duct Ø96.6; pad 38.3 × 27.7 at 49.0 from axis; 4× M3 on Ø19 + M6 at centre; prop Ø76 | ✗ §1.1 |
| 4" acrylic tube 300 (BR-101052-300) | 1 | BR-101052-300_RevB | OD 114.3; bore 101.6; end counterbore Ø104.25 × 24.3 deep, Ø105.35 lead-in; 4× Ø4.2 cord holes 3.4 from each end; 740 g calc / 746 g pub; 100 msw | ✓ |
| 4" flange (BR-100665) | 2 | BR-101040_RevC | OD 114.3; piston Ø103.91; bore Ø88.5; overall 27.0; shoulder 19.35; 6× M3 on Ø108; inner 4× M3 on Ø94 | ✗ §2 (7.65) |
| 4" flange seals and locking cord (reference) | 2 | WTE4-M-LOCKING-FLANGE-SEAL-R1-RP | 2 radial O-rings, 1 face O-ring, 2.8 mm cord. Grooves coincide with BR-101040 (to be confirmed in Stage 2) | O-ring source |
| 4" PC dome + PC ring (BR-100495) | 1 | WTE4-P-DOME-R4, WTE4-P-DOME-RETAINING-RING-R1 | Dome base Ø104.66 × 3.75; height 49.3; inner R43.5; wall 3.75; ring 6.69; 8× M3 on Ø108 | ✗ §2 |
| 4" Al end cap, 18-hole (BR-102993-003) | 1 | WTE4-M-END-CAP-18-HOLE-R2 | 10 = 6 + 4 spigot Ø88.2; 6× M3 on Ø108; 7 through + 11 M10×1.5 threaded | ✗ §1.2 |
| 3" Al tube 240 (BR-106278-240) | 2 | BR-106278-240_RevB | OD 86.5; bore 79.0; counterbore Ø80.23 / Ø81.35; 1000 msw | ✗ §2 (mass) |
| 3" flange (BR-100647) | 4 | BR-100416_RevC | OD 88.9; piston Ø79.93; bore Ø63.6; 27.0 overall; shoulder 19.35 (7.65 proud) | ✗ §2 (7.65 vs 7.9) |
| 3" end cap blank (BR-100949-999) | 2 | WTE3-M-END-CAP-R1 | 6.0 plate, no spigot; Ø95 over ears; 6× M3 on Ø82.6 | ✓ |
| 3" end cap 4× M10 (BR-100949-004) | 2 | WTE3-M-END-CAP-4-HOLE-R1 | As above + 4× M10. Uses: power penetrator + vent + 2 blanks | ✓ |
| 2" acrylic tube (BR-100230-101), cut to 60 | 1 | BR-100230-101_RevB | OD 58; bore 50.0; counterbore Ø51.25 / Ø52.5; cord holes Ø4.2 | ✗ §1.4 |
| 2" flange (BR-100276-998) | 1 | BR-102922-998_RevB | OD 58 (63.5 over tabs); piston Ø50.93; overall 21.5 | collar proud to be confirmed in Stage 2 |
| 2" flange-integral cap 2× M10 (BR-100276-002) | 1 | BR-102922-002_RevB | As flange + 2× M10 | ✓ |
| 2" acrylic blank cap (window) (BR-100094) | 1 | WTE2-P-END-CAP-R2 | Ø58 × 6.35; 6× M2 on Ø50.8; 500 msw | ✓ |
| WetLink penetrator M10 6.5 mm | 8 | WLP-M10-6.5MM-R1-PUBLIC | Ships as 4 closed shells, 0 solids; sewn to solids at import | Fitted to T200s |
| WetLink penetrator M10 4.5 mm | as map | WLP-M10-4.5MM | Hex 16, M10 thread, L 38 | Cable OD per device to be confirmed |
| WetLink penetrator M10 8.5 mm | 4 | WLP-M10-8.5MM | L 46 | Battery power, both ends of each pod cable |
| WetLink M10 nut / blank plug | ≈17 / 5 (final count in the Stage 3 BOM) | WL-M10-NUT, WL-M10-BLANK | Nut 16 A/F × 8. Nuts go on every through hole (7 hull + 4 per pod pair ×2 + 2 down-cam pod). Blanks: hull spare O270 + 2 per pod | ✓ |
| Vent M10 + plug | 4 | VENT-M10-R1, VENT-M10-PLUG-R1 | Hull 1, pods 2, down-cam pod 1 (§1.4) | ✓ |
| Switch M10 5 A | 1 | SWITCH-M10-5A-R1-RP | Ø18; L 60.3 overall | ✓ |
| Bar30 | 1 | BAR30-ASM-R2-PUBLIC | Ø16 body; includes a 296 mm cable stub | ✓ |
| Li-ion 4S 18 Ah | 2 | BATTERY-LI-4S-18AH-R1 | Ø75 × 141 | ✗ §2. Vendor file is an envelope cylinder; leads and XT90 are modelled from drawings (allowed simplification: cells internal) |
| Lumen R3 | 2 | LUMEN-ASM-R3-PUBLIC | Ø37 × 78.39 | ✓ |
| Low-light HD USB camera | 2 | LOW-LIGHT-HD-USB-CAMERA-R1 (linked from the product page as CAM-USB-WIDE-R1.zip) | PCB 32 × 32, holes 28 × 28, depth 29.35 with lens; FOV 80° × 64° | ✓ |
| Camera tilt mount | 1 | CAMTILT-P-LOW-LIGHT-HD-USB-R7 | Bracket only; servo not included | Servo drawing missing |
| DVL A50 | 1 | WL-11007-1_DVL (BR-101756) | Ø66 × 24.84; 4× M3 (4 deep) on Ø24.02 on the back face; cable exits the **side wall** at 45° | ✓ (cable route updated in Stage 2) |
| Basic ESC 30 A | 8 | BESC30-R3 | 51.3 × 17.1 × 7.3 | ✓ |
| SOS leak probe | 2 | SOS-ASM-LEAK-SENSOR-R1 | — | ✓ |
| Holybro Pixhawk 6C Mini (flight controller) | 1 | Pixhawk6c-mini-3D-CAD.stp (Holybro docs, Creo export 2023-04-13) | 53.3 × 39.0 × 16.2 | ✓ |
| Reference only | — | ETRAY-ASM-TRAY-WITH-ELECTRONICS-R1, NAVIGATOR-PCB-R1 | Layout reference, not in the assembly | — |

## 4. Still missing

| Item | Why it's missing | Action |
|---|---|---|
| Jetson Orin Nano Developer Kit STEP | NVIDIA Download Center needs a login | You download it and attach it. Search the Download Center for "Jetson Orin Nano Developer Kit 3D CAD (STEP)", and take the module STEP too if it's a separate file. |
| Hitec HS-5055MG | Manufacturer drawing not fetched yet | I'll model it from the Hitec datasheet drawing in Stage 3 unless you have the STEP |
| XT90 (Amass) | Same | Modelled from the Amass datasheet drawing |
| Fasteners | — | Modelled from ISO 4762 / 7089 / 10511 tables. No download needed. |

## 5. Next: Stage 2 (frame)

Stage 2 covers:

- the params file
- every HDPE plate as a 2D profile, then extruded, then exported to DXF
- the corrected hangers and decks (§1.1)
- an interference check of the frame against the vendor bodies



## 6. Decision log

| # | Finding | Decision (14 Nov 2026) | What changes |
|---|---|---|---|
| D1 | §1.1 T200 mounting | Duct-pad brackets. Thruster centres and axes unchanged. | Corner hangers become 45° HDPE pad plates 49.0 mm inboard of each vectored axis. Sponson decks get pad webs at \|Y\| 136–146. Spoke hubs deleted. |
| D2 | §1.4 Down-cam tube | Cut BR-100230-101 to 60 mm and re-machine the cut end to the vendor profile. | New custom part with its own drawing. Vent plug added to the pod. |
| D3 | §1.3 ESC heat path | Split 6061 ring clamped in the rear flange bore (Ø88.5). | Thermal bridge redesigned. End-cap inner face left to the penetrator nuts. |
| D4 | Flight controller | Holybro Pixhawk 6C Mini (official STEP). | Tray layout uses the 53.3 × 39.0 × 16.2 envelope. |
| D5 | §1.2 Penetrator map | Remap to the vendor hole pattern as in img/rear_cap_map.png (not contested). | params file uses the vendor hole table. |

## 7. Stage 2–3 changes found during assembly and checks (19 Nov 2026)

These were not in the frozen spec. Each one came out of an interference, an interface or a failed check during the build. The full table and reasons are in README.md, "Deviations".

- **D1 implementation.**
  - Vectored thrusters mount pad-up under corner arms at Z 25–35. A pad facing inboard would put the hanger through the side-plate wing.
  - The sponson decks are deleted. Once thrusters carry on the pads the decks bear no load, and the spec's X ±40 foam-rod wing nuts sat inside them.
- **Pod removal.** The 3" end-cap ears (Ø95) cannot pass a Ø90 bulkhead hole, so the holes now have keyways.
- **Ballast reduced to 4 plates (200 g each).** With every fastener modelled, net buoyancy was +0.43 kg. After the trim and the foam bridge over the strap gaps it is +0.90 kg (fresh), +0.83 kg (pool).
- **Thrust plane to CG offset.** It is now 10 mm, not the "≤ 2 mm" claimed in the frozen spec.
- **Fastener scheme.** No threads go into HDPE edges. 6061 angles carry the plate-to-plate joints, and brass heat-set inserts take every blind fastener in HDPE.
