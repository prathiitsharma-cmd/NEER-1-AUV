# NEER-1 — Bill of materials

Generated from the CAD registry (`cad/bom.py`). Quantities are counted from the parts placed in the model. COTS parts are cited by manufacturer; the competition originality rule is respected because every vendor model is used unmodified and declared here.

| Group | Part | Qty | Material | Source | Dimension verification |
|---|---|---|---|---|---|
| CABLES | CABLE_BATT | 2 | CABLE | cable route (swept) | - |
| CABLES | CABLE_DOWNCAM_FEED | 1 | CABLE | cable route (swept) | - |
| CABLES | CABLE_DOWNCAM_TAIL | 1 | CABLE | cable route (swept) | - |
| CABLES | CABLE_DVL_FEED | 1 | CABLE | cable route (swept) | - |
| CABLES | CABLE_DVL_TAIL | 1 | CABLE | cable route (swept) | - |
| CABLES | CABLE_FEED | 8 | CABLE | cable route (swept) | - |
| CABLES | CABLE_HARNESS | 2 | CABLE | cable route (swept) | - |
| CABLES | CABLE_LIGHT_FEED | 2 | CABLE | cable route (swept) | - |
| CABLES | CABLE_LIGHT_TAIL | 2 | CABLE | cable route (swept) | - |
| CABLES | CABLE_TAIL | 8 | CABLE | cable route (swept) | - |
| ELECTRONICS | BUSBAR_NEG | 1 | COPPER | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| ELECTRONICS | BUSBAR_POS | 1 | COPPER | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| ELECTRONICS | CAM_TILT_MOUNT | 1 | VENDOR | cad.bluerobotics.com/CAMTILT-P-LOW-LIGHT-HD-USB-R7.zip | Official STEP |
| ELECTRONICS | ESC | 8 | VENDOR | cad.bluerobotics.com/BESC30-R3.zip | Official STEP |
| ELECTRONICS | FWD_CAMERA | 1 | VENDOR | cad.bluerobotics.com/CAM-USB-WIDE-R1.zip (LOW-LIGHT-HD-USB-CAMERA-R1) | Official STEP |
| ELECTRONICS | HEAT_SPREADER | 1 | AL6061 | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| ELECTRONICS | JETSON_CONN | 1 | JETSON | NVIDIA published envelope 100x79x21 (dev-kit STEP behind login, not supplied) | ESTIMATED internals; envelope verified |
| ELECTRONICS | JETSON_FAN | 1 | JETSON | NVIDIA published envelope 100x79x21 (dev-kit STEP behind login, not supplied) | ESTIMATED internals; envelope verified |
| ELECTRONICS | JETSON_FEET | 1 | JETSON | NVIDIA published envelope 100x79x21 (dev-kit STEP behind login, not supplied) | ESTIMATED internals; envelope verified |
| ELECTRONICS | JETSON_HEATSINK | 1 | JETSON | NVIDIA published envelope 100x79x21 (dev-kit STEP behind login, not supplied) | ESTIMATED internals; envelope verified |
| ELECTRONICS | JETSON_MODULE | 1 | JETSON | NVIDIA published envelope 100x79x21 (dev-kit STEP behind login, not supplied) | ESTIMATED internals; envelope verified |
| ELECTRONICS | JETSON_PCB | 1 | JETSON | NVIDIA published envelope 100x79x21 (dev-kit STEP behind login, not supplied) | ESTIMATED internals; envelope verified |
| ELECTRONICS | PIXHAWKC_MINI | 1 | VENDOR | docs.holybro.com/autopilot/pixhawk-6c-mini/download (Pixhawk6c-mini-3D-CAD.stp) | Official STEP |
| ELECTRONICS | PIXHAWK_PAD | 1 | EPDM | 3M foam pad | - |
| ELECTRONICS | SPREADER_STANDOFF | 6 | NYLON | PA66 spacer M3 x 7.5 | - |
| ELECTRONICS | THERMAL_BRIDGE | 2 | AL6061 | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| ELECTRONICS | THERMAL_RING | 1 | AL6061 | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| ELECTRONICS | TILT_SERVO | 1 | NYLON | Hitec HS-5055MG datasheet dims 22.8x11.6x24.0 | Modelled from datasheet |
| ELECTRONICS | TRAY | 1 | HDPE | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| ELECTRONICS | TRAY_HANGER | 1 | AL6061 | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| ELECTRONICS | XT90 | 2 | NYLON | Amass XT90 drawing (housing 21 wide) | Modelled; length ESTIMATED |
| FASTENERS | ARM_SP nut | 8 | SS316 | ISO 10511 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | ARM_SP screw | 8 | SS316 | ISO 4762 M5x25 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | ARM_SP washer | 8 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | ARM_SP washer2 | 8 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | ARM_TOP screw | 8 | SS316 | ISO 4762 M5x12 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | ARM_TOP washer | 8 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | BALLAST screw | 4 | SS316 | ISO 4762 M5x16 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | BALLAST washer | 4 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | BH_BK nut | 16 | SS316 | ISO 10511 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | BH_BK screw | 16 | SS316 | ISO 4762 M5x25 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | BH_BK washer | 16 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | BH_BK washer2 | 16 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | BH_SP nut | 16 | SS316 | ISO 10511 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | BH_SP screw | 16 | SS316 | ISO 4762 M5x25 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | BH_SP washer | 16 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | BH_SP washer2 | 16 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | CAP4_SCREW | 6 | SS316 | ISO 4762 M3x12 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | DCAM_CLAMP nut | 2 | SS316 | ISO 10511 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | DCAM_CLAMP screw | 2 | SS316 | ISO 4762 M5x90 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | DCAM_CLAMP washer | 2 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | DCAM_CLAMP washer2 | 2 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | DCAM_WIN_SCREW | 6 | SS316 | ISO 4762 M2x8 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | DOME4_SCREW | 6 | SS316 | ISO 4762 M3x12 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | DVLB_KEEL screw | 2 | SS316 | ISO 4762 M5x10 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | DVLB_KEEL washer | 2 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | DVLB_TOP screw | 2 | SS316 | ISO 4762 M5x12 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | DVLB_TOP washer | 2 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | DVL_SCREW | 4 | SS316 | ISO 4762 M3x10 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | FISH nut | 8 | SS316 | ISO 10511 M4 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | FISH screw | 8 | SS316 | ISO 4762 M4x25 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | FISH washer | 8 | SS316 | ISO 7089 M4 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | FISH washer2 | 8 | SS316 | ISO 7089 M4 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | INSERT | 8 | BRASS | heat-set insert M5x10 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | INSERT_ARM | 8 | BRASS | heat-set insert M5x8 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | INSERT_DVLB | 2 | BRASS | heat-set insert M5x8 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | INSERT_KEEL | 2 | BRASS | heat-set insert M5x8 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | INSERT_LB | 4 | BRASS | heat-set insert M4x8 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | INSERT_LBC | 4 | BRASS | heat-set insert M4x6 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | INSERT_TRAY | 6 | BRASS | heat-set insert M3x5.7 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | KEEL_BH nut | 4 | SS316 | ISO 10511 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | KEEL_BH screw | 4 | SS316 | ISO 4762 M5x25 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | KEEL_BH washer | 4 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | KEEL_BH washer2 | 4 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | KEEL_X nut | 2 | SS316 | ISO 10511 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | KEEL_X screw | 2 | SS316 | ISO 4762 M5x25 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | KEEL_X washer | 2 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | KEEL_X washer2 | 2 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | LB screw | 4 | SS316 | ISO 4762 M4x16 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | LB washer | 4 | SS316 | ISO 7089 M4 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | LBC screw | 4 | SS316 | ISO 4762 M4x30 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | LBC washer | 4 | SS316 | ISO 7089 M4 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | PAD | 8 | SS316 | ISO 4762 M6x20 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | PAD | 32 | SS316 | ISO 4762 M3x16 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | POD_SCREW | 24 | SS316 | ISO 4762 M3x12 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | SPREADER_SCREW | 6 | SS316 | ISO 4762 M3x16 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | THERMAL_BRIDGE_SCREW | 2 | SS316 | ISO 4762 M3x10 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | TRAY_HANGER_SCREW | 1 | SS316 | ISO 4762 M3x8 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | WEB screw | 8 | SS316 | ISO 4762 M5x20 | Standard dimensions (ISO/DIN/AS568 table) |
| FASTENERS | WEB washer | 8 | SS316 | ISO 7089 M5 | Standard dimensions (ISO/DIN/AS568 table) |
| FOAM_BALLAST | BALLAST | 4 | SS316 | SS316 38x15x44 | - |
| FOAM_BALLAST | FOAM | 2 | FOAM | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| FOAM_BALLAST | FOAM_MID | 1 | FOAM | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| FOAM_BALLAST | FOAM_ROD | 4 | NYLON | PA6 rod Ø8 M8 ends | - |
| FOAM_BALLAST | WING | 8 | NYLON | DIN 315 M8 nylon | Standard dimensions (ISO/DIN/AS568 table) |
| FOAM_BALLAST | WING_W | 8 | NYLON | ISO 7089 M8 nylon | Standard dimensions (ISO/DIN/AS568 table) |
| FRAME | ANGLE_ARM | 8 | AL6061 | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| FRAME | ANGLE_BH | 16 | AL6061 | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| FRAME | ANGLE_KEEL | 2 | AL6061 | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| FRAME | ARM | 4 | HDPE | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| FRAME | BULKHEAD | 2 | HDPE | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| FRAME | FISHPLATE | 4 | AL6061 | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| FRAME | HULL_STRAP | 2 | HDPE | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| FRAME | KEEL | 1 | HDPE | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| FRAME | LINER_HULL | 2 | EPDM | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| FRAME | LINER_POD | 4 | EPDM | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| FRAME | SIDE_PLATE | 2 | HDPE | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| FRAME | WEB | 4 | HDPE | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| HULL | BAR30 | 1 | VENDOR | cad.bluerobotics.com/BAR30-ASM-R2-PUBLIC.zip | Official STEP (cable stub removed) |
| HULL | DOME4 | 1 | VENDOR | cad.bluerobotics.com/WTE4_DOME_AND_RETAINING_RING_BR-100495.zip | Official STEP; 81 g / 500 m per DS |
| HULL | DOME4_RING | 1 | VENDOR | cad.bluerobotics.com/WTE4_DOME_AND_RETAINING_RING_BR-100495.zip | Official STEP; 81 g / 500 m per DS |
| HULL | ENDCAP4H | 1 | VENDOR | cad.bluerobotics.com/WTE4_END_CAP_18xM10_BR-102993-003.zip (R2) | Official STEP; 7 thru + 11 tapped verified |
| HULL | FLANGE4 | 2 | VENDOR | cad.bluerobotics.com/WTE4_FLANGE_RAILS_BR-100665.zip (BR-101040 Rev C) | Official STEP; piston Ø103.91 vs DS |
| HULL | HULL_TUBE | 1 | VENDOR | cad.bluerobotics.com/WTE4_ACRYLIC_TUBES_BR-101052-XXX.zip (Rev B) | Official STEP; OD/ID vs datasheet C.6 |
| HULL | KILL | 1 | VENDOR | cad.bluerobotics.com/SWITCH-M10-5A-R1.zip | Official STEP |
| HULL | ORING4 | 4 | EPDM | AS568-153 (per WTE gland) | Standard dimensions (ISO/DIN/AS568 table) |
| HULL | ORING4_FACE | 2 | EPDM | AS568-154 face | Standard dimensions (ISO/DIN/AS568 table) |
| HULL | PEN | 8 | VENDOR | cad.bluerobotics.com/WLP-M10-6.5MM-R1.zip | Official (surface model sewn; clash-check proxy = 8.5 mm body) |
| HULL | PEN_BATT | 2 | VENDOR | cad.bluerobotics.com/WLP-M10-8.5MM-R1.zip | Official STEP |
| HULL | PEN_DOWNCAM | 1 | VENDOR | cad.bluerobotics.com/WLP-M10-4.5MM-R1.zip | Official STEP |
| HULL | PEN_DVL | 1 | VENDOR | cad.bluerobotics.com/WLP-M10-4.5MM-R1.zip | Official STEP |
| HULL | PEN_LIGHT | 2 | VENDOR | cad.bluerobotics.com/WLP-M10-4.5MM-R1.zip | Official STEP |
| HULL | PEN_SPARE | 1 | VENDOR | cad.bluerobotics.com/WL-M10-BLANK-PUBLIC.zip | Official STEP |
| HULL | VENT | 1 | VENDOR | cad.bluerobotics.com/VENT-M10-R1.zip + VENT-M10-PLUG-R1.zip | Official STEP |
| HULL | VENT_PLUG_HULL | 1 | VENDOR | cad.bluerobotics.com/VENT-M10-R1.zip + VENT-M10-PLUG-R1.zip | Official STEP |
| HULL | WLNUT | 7 | AL6061 | cad.bluerobotics.com/WL-M10-NUT-R1.zip | Official STEP |
| PODS | BATTERY | 2 | VENDOR | COTS Blue Robotics BR-104219 (4S 18Ah) | - |
| PODS | ORING3 | 8 | EPDM | AS568 per WTE3 gland | Standard dimensions (ISO/DIN/AS568 table) |
| PODS | ORING3_FACE | 4 | EPDM | AS568 face | Standard dimensions (ISO/DIN/AS568 table) |
| PODS | POD | 4 | VENDOR | cad.bluerobotics.com/WTE3_END_CAP_* (R1) | Official STEP; ears Ø95 -> bulkhead keyways |
| PODS | POD_BLANK | 4 | VENDOR | cad.bluerobotics.com/WL-M10-BLANK-PUBLIC.zip | Official STEP |
| PODS | POD_FLANGE | 4 | VENDOR | cad.bluerobotics.com/WTE3_FLANGE_RAILS_BR-100647.zip (BR-100416 Rev C) | Official STEP |
| PODS | POD_NUT | 8 | AL6061 | cad.bluerobotics.com/WL-M10-NUT-R1.zip | Official STEP |
| PODS | POD_POWER | 2 | VENDOR | cad.bluerobotics.com/WLP-M10-8.5MM-R1.zip | Official STEP |
| PODS | POD_TUBE | 2 | VENDOR | cad.bluerobotics.com/WTE3_ALUMINUM_TUBES_BR-106278-XXX.zip (Rev B) | Official STEP; mass conflicts with DS (598 vs 530 g) |
| PODS | POD_VENT | 2 | VENDOR | cad.bluerobotics.com/VENT-M10-R1.zip + VENT-M10-PLUG-R1.zip | Official STEP |
| SENSORS | ANGLE_DVL | 1 | AL6061 | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| SENSORS | DCAM | 1 | VENDOR | cad.bluerobotics.com/WTE2_FLANGE_CAP_RAILS_2xM10_BR-100276-002.zip | Official STEP |
| SENSORS | DCAM_CAMERA | 1 | VENDOR | cad.bluerobotics.com/CAM-USB-WIDE-R1.zip (LOW-LIGHT-HD-USB-CAMERA-R1) | Official STEP |
| SENSORS | DCAM_CLAMP | 2 | HDPE | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| SENSORS | DCAM_FLANGE | 1 | VENDOR | cad.bluerobotics.com/WTE2_FLANGE_RAILS_BR-100276-998.zip (BR-102922-998 Rev B) | Official STEP |
| SENSORS | DCAM_HOLDER | 1 | HDPE | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| SENSORS | DCAM_NUT | 2 | AL6061 | cad.bluerobotics.com/WL-M10-NUT-R1.zip | Official STEP |
| SENSORS | DCAM_PEN | 1 | VENDOR | cad.bluerobotics.com/WLP-M10-4.5MM-R1.zip | Official STEP |
| SENSORS | DCAM_TUBE | 1 | ACRYLIC | BR-100230-101 Rev B STEP, cut + re-machined (D2) | Derived from official STEP; drawing required |
| SENSORS | DCAM_VENT | 1 | VENDOR | cad.bluerobotics.com/VENT-M10-R1.zip + VENT-M10-PLUG-R1.zip | Official STEP |
| SENSORS | DCAM_WINDOW | 1 | VENDOR | cad.bluerobotics.com/WTE2_END_CAP_ACRYLIC_BLANK_BR-100094.zip (R2) | Official STEP |
| SENSORS | DVL_A50 | 1 | VENDOR | cad.bluerobotics.com/DVL_A50_BR-101756.zip (Water Linked WL-11007-1) | Official STEP |
| SENSORS | DVL_BRACKET | 1 | HDPE | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| SENSORS | LIGHT_BRKT | 4 | HDPE | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| SENSORS | LINER_DCAM | 1 | EPDM | Own design (cad/parts/*.py, params.py) | Dimensioned in params.py; [SPEC]/[CALC] tags |
| SENSORS | LUMEN | 2 | VENDOR | cad.bluerobotics.com/LUMEN-LIGHT-R3-PUBLIC.zip | Official STEP |
| SENSORS | ORING2 | 4 | EPDM | AS568 per WTE2 gland | Standard dimensions (ISO/DIN/AS568 table) |
| SENSORS | ORING2_FACE | 1 | EPDM | AS568 face | Standard dimensions (ISO/DIN/AS568 table) |
| THRUSTERS | T200 | 4 | VENDOR | cad.bluerobotics.com/T200_THRUSTER_BR-100545_BR-100228.zip (T200.STEP, rev 14 Jan 2025) | Official STEP; L 113.42, pad 4xM3+M6 verified vs product page |
| THRUSTERS | T200 | 4 | VENDOR | cad.bluerobotics.com/T200_THRUSTER_BR-100545_BR-100228.zip (T200.STEP, rev 14 Jan 2025) | Official STEP; L 113.42, pad 4xM3+M6 verified vs product page |