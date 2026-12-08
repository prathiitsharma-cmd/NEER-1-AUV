# NEER-1 — Interference, clearance and envelope check

Method: every pair of the assembly's items whose bounding boxes come within 0.5 mm of each other was intersected with OpenCascade (`cad/checks.py`); intersections above 1 mm³ are listed. Parts within one vendor sub-assembly, and parts within one bolt stack, are not checked against each other.

## Envelope

Actual extents including cables and fasteners: **456.2 × 486.6 × 296.0 mm (X × Y × Z)** (limit 500 × 500 × 300). Spec estimate was ≈ 495 × 494 × 298. Measured on the exact B-rep bounding box of every item (`cad/envelope.py`, output `out/envelope.json`); the render camera uses looser mesh boxes.

## Summary

| Kind | Count |
|---|---|
| thread/insert engagement (intended) | 186 |
| harness join / breakout (intended) | 24 |
| tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) | 30 |

## Clashes (0)

None.

## Intended overlaps (240): thread engagement, insert interference, O-ring/liner squeeze

| A | B | Overlap (mm³) | Kind |
|---|---|---|---|
| CABLE_HARNESS_S | CABLE_RR_TAIL | 327.6 | harness join / breakout (intended) |
| CABLE_HARNESS_P | CABLE_RL_TAIL | 327.5 | harness join / breakout (intended) |
| CABLE_HARNESS_P | CABLE_RL_FEED | 322.9 | harness join / breakout (intended) |
| CABLE_HARNESS_S | CABLE_RR_FEED | 322.9 | harness join / breakout (intended) |
| CABLE_HARNESS_P | CABLE_VFL_FEED | 293.7 | harness join / breakout (intended) |
| CABLE_HARNESS_P | CABLE_VRL_FEED | 293.7 | harness join / breakout (intended) |
| CABLE_HARNESS_S | CABLE_VFR_FEED | 293.7 | harness join / breakout (intended) |
| CABLE_HARNESS_S | CABLE_VRR_FEED | 293.7 | harness join / breakout (intended) |
| CABLE_HARNESS_P | CABLE_FL_TAIL | 256.9 | harness join / breakout (intended) |
| CABLE_HARNESS_S | CABLE_FR_TAIL | 256.8 | harness join / breakout (intended) |
| CABLE_VFL_TAIL | CABLE_VRL_TAIL | 170.3 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_VFR_TAIL | CABLE_VRR_TAIL | 170.3 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_FL_TAIL | CABLE_VRL_TAIL | 154.8 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_FR_TAIL | CABLE_VRR_TAIL | 154.8 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_HARNESS_P | CABLE_LIGHT_P_FEED | 142.0 | harness join / breakout (intended) |
| CABLE_HARNESS_P | CABLE_DVL_FEED | 142.0 | harness join / breakout (intended) |
| CABLE_HARNESS_S | CABLE_LIGHT_S_FEED | 142.0 | harness join / breakout (intended) |
| CABLE_HARNESS_S | CABLE_DOWNCAM_FEED | 142.0 | harness join / breakout (intended) |
| FOAM_ROD_-150.0 | WING_-150.0_1 | 137.7 | thread/insert engagement (intended) |
| FOAM_ROD_-150.0 | WING_-150.0_-1 | 137.7 | thread/insert engagement (intended) |
| FOAM_ROD_-20.0 | WING_-20.0_1 | 137.7 | thread/insert engagement (intended) |
| FOAM_ROD_-20.0 | WING_-20.0_-1 | 137.7 | thread/insert engagement (intended) |
| FOAM_ROD_20.0 | WING_20.0_1 | 137.7 | thread/insert engagement (intended) |
| FOAM_ROD_20.0 | WING_20.0_-1 | 137.7 | thread/insert engagement (intended) |
| FOAM_ROD_150.0 | WING_150.0_1 | 137.7 | thread/insert engagement (intended) |
| FOAM_ROD_150.0 | WING_150.0_-1 | 137.7 | thread/insert engagement (intended) |
| CABLE_HARNESS_P | CABLE_VRL_TAIL | 111.6 | harness join / breakout (intended) |
| CABLE_HARNESS_S | CABLE_VRR_TAIL | 111.6 | harness join / breakout (intended) |
| CABLE_FL_TAIL | CABLE_RL_TAIL | 93.8 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_FR_TAIL | CABLE_RR_TAIL | 93.8 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_HARNESS_P | CABLE_LIGHT_P_TAIL | 93.2 | harness join / breakout (intended) |
| CABLE_HARNESS_S | CABLE_LIGHT_S_TAIL | 93.2 | harness join / breakout (intended) |
| CABLE_RL_TAIL | CABLE_DVL_TAIL | 88.4 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_RR_TAIL | CABLE_DOWNCAM_TAIL | 88.3 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_HARNESS_P | CABLE_DVL_TAIL | 84.3 | harness join / breakout (intended) |
| CABLE_HARNESS_S | CABLE_DOWNCAM_TAIL | 84.3 | harness join / breakout (intended) |
| CABLE_FL_TAIL | CABLE_LIGHT_P_TAIL | 80.4 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_FR_TAIL | CABLE_LIGHT_S_TAIL | 80.4 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_FL_TAIL | CABLE_VFL_TAIL | 78.1 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_FR_TAIL | CABLE_VFR_TAIL | 78.1 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_LIGHT_P_TAIL | CABLE_DVL_TAIL | 76.1 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_LIGHT_S_TAIL | CABLE_DOWNCAM_TAIL | 76.1 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_RR_TAIL | CABLE_LIGHT_S_TAIL | 74.9 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_RL_TAIL | CABLE_LIGHT_P_TAIL | 74.8 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| VENT_I120 | VENT_PLUG_HULL | 67.7 | thread/insert engagement (intended) |
| CABLE_VRL_TAIL | CABLE_LIGHT_P_TAIL | 54.0 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_VRR_TAIL | CABLE_LIGHT_S_TAIL | 54.0 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_RL_TAIL | CABLE_VRL_TAIL | 53.2 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_RR_TAIL | CABLE_VRR_TAIL | 53.2 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| T200_FL__T200_BODY | PAD_FL_5.25_0.0 | 52.1 | thread/insert engagement (intended) |
| T200_FR_s5 | PAD_FR_5.25_0.0 | 52.1 | thread/insert engagement (intended) |
| T200_RL_s5 | PAD_RL_5.25_0.0 | 52.1 | thread/insert engagement (intended) |
| T200_RR__T200_BODY | PAD_RR_5.25_0.0 | 52.1 | thread/insert engagement (intended) |
| INSERT_VFL_37.0 | WEB_VFL_37.0_screw | 49.7 | thread/insert engagement (intended) |
| INSERT_VFL_110.0 | WEB_VFL_110.0_screw | 49.7 | thread/insert engagement (intended) |
| INSERT_VFR_37.0 | WEB_VFR_37.0_screw | 49.7 | thread/insert engagement (intended) |
| INSERT_VFR_110.0 | WEB_VFR_110.0_screw | 49.7 | thread/insert engagement (intended) |
| INSERT_VRL_37.0 | WEB_VRL_37.0_screw | 49.7 | thread/insert engagement (intended) |
| INSERT_VRL_110.0 | WEB_VRL_110.0_screw | 49.7 | thread/insert engagement (intended) |
| INSERT_VRR_37.0 | WEB_VRR_37.0_screw | 49.7 | thread/insert engagement (intended) |
| INSERT_VRR_110.0 | WEB_VRR_110.0_screw | 49.7 | thread/insert engagement (intended) |
| CABLE_FL_TAIL | CABLE_DVL_TAIL | 47.6 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_FR_TAIL | CABLE_DOWNCAM_TAIL | 47.6 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| INSERT_ARM_FL_135.5 | ARM_TOP_FL_135.5_screw | 43.9 | thread/insert engagement (intended) |
| INSERT_ARM_FL_162.5 | ARM_TOP_FL_162.5_screw | 43.9 | thread/insert engagement (intended) |
| INSERT_ARM_FR_135.5 | ARM_TOP_FR_135.5_screw | 43.9 | thread/insert engagement (intended) |
| INSERT_ARM_FR_162.5 | ARM_TOP_FR_162.5_screw | 43.9 | thread/insert engagement (intended) |
| INSERT_ARM_RL_135.5 | ARM_TOP_RL_135.5_screw | 43.9 | thread/insert engagement (intended) |
| INSERT_ARM_RL_162.5 | ARM_TOP_RL_162.5_screw | 43.9 | thread/insert engagement (intended) |
| INSERT_ARM_RR_135.5 | ARM_TOP_RR_135.5_screw | 43.9 | thread/insert engagement (intended) |
| INSERT_ARM_RR_162.5 | ARM_TOP_RR_162.5_screw | 43.9 | thread/insert engagement (intended) |
| INSERT_DVLB_167.5 | DVLB_TOP_167.5_screw | 43.9 | thread/insert engagement (intended) |
| INSERT_DVLB_192.5 | DVLB_TOP_192.5_screw | 43.9 | thread/insert engagement (intended) |
| CABLE_VFL_TAIL | CABLE_LIGHT_P_TAIL | 41.4 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| CABLE_VFR_TAIL | CABLE_LIGHT_S_TAIL | 41.4 | tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py) |
| DOME4_RING | DOME4_SCREW_0 | 40.7 | thread/insert engagement (intended) |
| DOME4_RING | DOME4_SCREW_1 | 40.7 | thread/insert engagement (intended) |
| DOME4_RING | DOME4_SCREW_2 | 40.7 | thread/insert engagement (intended) |
| DOME4_RING | DOME4_SCREW_3 | 40.7 | thread/insert engagement (intended) |
| DOME4_RING | DOME4_SCREW_4 | 40.7 | thread/insert engagement (intended) |

## Clearances under 1 mm between parts that are not bolted together

| A | B | Gap (mm) | Note |
|---|---|---|---|
| ARM_FL | T200_FL__T200_BODY | 0.0 | corner arm to duct outside the pad (pad face is the bolted contact) |
| WEB_VFL | T200_VFL__T200_BODY | 0.0 | web to duct outside the pad |
| FOAM_MID | SIDE_PLATE_P | 1.0 | foam block to side plate (spec 1 mm) |
| FOAM_FWD | DOME4_RING | 3.26 | foam saddle to dome-ring ears |
| FOAM_MID | HULL_TUBE | 3.35 | foam saddle to hull |
| HULL_TUBE | BULKHEAD_FWD | 1.35 | hull to saddle (liner fills) |
| POD_P_TUBE | BULKHEAD_FWD | 1.75 | pod to bulkhead hole (liner fills) |
| POD_P_CAP_FWD | BULKHEAD_FWD | 32.66 | pod cap ears to keyed hole |
| TRAY | HULL_TUBE | 1.74 | electronics tray to hull bore (removable) |
| JETSON_PCB | HULL_TUBE | 8.37 | Jetson to hull bore |
| XT90_20.0 | HULL_TUBE | 3.69 | XT90 to hull bore |
| TILT_SERVO | HULL_TUBE | 7.41 | tilt servo to hull bore |
| FWD_CAMERA__PCB | DOME4 | 33.91 | camera to dome |
| THERMAL_RING | FLANGE4_AFT | 0.05 | ring OD to flange bore (contact by design) |
| T200_VFL__T200_BODY | T200_VRL__T200_BODY | None | adjacent vertical thrusters (name not found) |
| T200_FL__T200_BODY | LIGHT_BRKT_P_LOWER | 12.0 | thruster to light clamp |
| LIGHT_BRKT_P_LOWER | ARM_FL | 2.0 | light clamp to corner arm |
| DCAM_CLAMP_BLOCK | POD_S_CAP_FWD | 8.35 | down-cam clamp to stbd pod cap |
| DVL_BRACKET | POD_P_CAP_FWD | 18.35 | DVL bracket to port pod cap |
| DVL_A50__PEEK | KEEL | 0.0 | DVL to keel |
| WING_20.0_1 | WEB_VFL | 4.0 | foam-rod wing nut to thruster web |
| BALLAST_P_78.0 | BH_SP_FWD_1_-136.0_screw | 8.75 | ballast plate to angle bolt head |
| HARNESS_P | BULKHEAD_AFT | 1.0 | harness to bulkhead window |
| HARNESS_P | POD_P_TUBE | 65.44 | harness to pod |