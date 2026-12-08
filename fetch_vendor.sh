#!/usr/bin/env bash
# Re-download the unmodified manufacturer CAD used by NEER-1 into ./vendor (names as used by cad/assembly.py).
set -e; mkdir -p vendor/_zips && cd vendor/_zips
curl -sSLO 'https://cad.bluerobotics.com/T200_THRUSTER_BR-100545_BR-100228.zip'
curl -sSLO 'https://cad.bluerobotics.com/WTE4_ACRYLIC_TUBES_BR-101052-XXX.zip'
curl -sSLO 'https://cad.bluerobotics.com/WTE4_FLANGE_RAILS_BR-100665.zip'
curl -sSLO 'https://cad.bluerobotics.com/WTE4-M-LOCKING-FLANGE-SEAL-R1.zip'
curl -sSLO 'https://cad.bluerobotics.com/WTE4_DOME_AND_RETAINING_RING_BR-100495.zip'
curl -sSLO 'https://cad.bluerobotics.com/WTE4_END_CAP_18xM10_BR-102993-003.zip'
curl -sSLO 'https://cad.bluerobotics.com/WTE3_ALUMINUM_TUBES_BR-106278-XXX.zip'
curl -sSLO 'https://cad.bluerobotics.com/WTE3_FLANGE_RAILS_BR-100647.zip'
curl -sSLO 'https://cad.bluerobotics.com/WTE3_END_CAP_BLANK_BR-100949-999.zip'
curl -sSLO 'https://cad.bluerobotics.com/WTE3_END_CAP_4xM10_BR-100949-004.zip'
curl -sSLO 'https://cad.bluerobotics.com/WTE2_ACRYLIC_TUBES_BR-100230-XXX.zip'
curl -sSLO 'https://cad.bluerobotics.com/WTE2_FLANGE_RAILS_BR-100276-998.zip'
curl -sSLO 'https://cad.bluerobotics.com/WTE2_FLANGE_CAP_RAILS_2xM10_BR-100276-002.zip'
curl -sSLO 'https://cad.bluerobotics.com/WTE2_END_CAP_ACRYLIC_BLANK_BR-100094.zip'
curl -sSLO 'https://cad.bluerobotics.com/WLP-M10-6.5MM-R1.zip'
curl -sSLO 'https://cad.bluerobotics.com/WLP-M10-4.5MM-R1.zip'
curl -sSLO 'https://cad.bluerobotics.com/WLP-M10-8.5MM-R1.zip'
curl -sSLO 'https://cad.bluerobotics.com/WL-M10-NUT-R1.zip'
curl -sSLO 'https://cad.bluerobotics.com/WL-M10-BLANK-PUBLIC.zip'
curl -sSLO 'https://cad.bluerobotics.com/VENT-M10-R1.zip'
curl -sSLO 'https://cad.bluerobotics.com/VENT-M10-PLUG-R1.zip'
curl -sSLO 'https://cad.bluerobotics.com/SWITCH-M10-5A-R1.zip'
curl -sSLO 'https://cad.bluerobotics.com/BAR30-ASM-R2-PUBLIC.zip'
curl -sSLO 'https://cad.bluerobotics.com/BATTERY-LI-4S-18AH-R1.zip'
curl -sSLO 'https://cad.bluerobotics.com/LUMEN-LIGHT-R3-PUBLIC.zip'
curl -sSLO 'https://cad.bluerobotics.com/CAM-USB-WIDE-R1.zip'
curl -sSLO 'https://cad.bluerobotics.com/CAMTILT-P-LOW-LIGHT-HD-USB-R7.zip'
curl -sSLO 'https://cad.bluerobotics.com/DVL_A50_BR-101756.zip'
curl -sSLO 'https://cad.bluerobotics.com/BESC30-R3.zip'
curl -sSLO 'https://cad.bluerobotics.com/SOS-ASM-LEAK-SENSOR-R1.zip'
curl -sSLO 'https://cad.bluerobotics.com/ETRAY-ASM-TRAY-WITH-ELECTRONICS-R1.zip'
curl -sSLO 'https://cad.bluerobotics.com/NAVIGATOR-PCB-R1.zip'
for z in *.zip; do unzip -oq "$z" -d "${z%.zip}"; done
cd ..
find _zips -name 'T200.STEP' -exec cp {} 'T200__T200.STEP' \; -quit
find _zips -name 'BR-101052-300_RevB.STEP' -exec cp {} 'WTE4_TUBE_ACRYLIC_300__BR-101052-300_RevB.STEP' \; -quit
find _zips -name 'BR-101040_RevC.step' -exec cp {} 'WTE4_FLANGE__BR-101040_RevC.step' \; -quit
find _zips -name 'WTE4-M-LOCKING-FLANGE-SEAL-R1-RP.STEP' -exec cp {} 'WTE4_FLANGE_SEALS_REF__WTE4-M-LOCKING-FLANGE-SEAL-R1-RP.STEP' \; -quit
find _zips -name 'WTE4-P-DOME-R4.STEP' -exec cp {} 'WTE4_DOME_PC__WTE4-P-DOME-R4.STEP' \; -quit
find _zips -name 'WTE4-P-DOME-RETAINING-RING-R1.STEP' -exec cp {} 'WTE4_DOME_RING_PC__WTE4-P-DOME-RETAINING-RING-R1.STEP' \; -quit
find _zips -name 'WTE4-M-END-CAP-18-HOLE-R2.STEP' -exec cp {} 'WTE4_ENDCAP_18H__WTE4-M-END-CAP-18-HOLE-R2.STEP' \; -quit
find _zips -name 'BR-106278-240_RevB.STEP' -exec cp {} 'WTE3_TUBE_AL_240__BR-106278-240_RevB.STEP' \; -quit
find _zips -name 'BR-100416_RevC.step' -exec cp {} 'WTE3_FLANGE__BR-100416_RevC.step' \; -quit
find _zips -name 'WTE3-M-END-CAP-R1.STEP' -exec cp {} 'WTE3_ENDCAP_BLANK__WTE3-M-END-CAP-R1.STEP' \; -quit
find _zips -name 'WTE3-M-END-CAP-4-HOLE-R1.STEP' -exec cp {} 'WTE3_ENDCAP_4H__WTE3-M-END-CAP-4-HOLE-R1.STEP' \; -quit
find _zips -name 'BR-100230-101_RevB.STEP' -exec cp {} 'WTE2_TUBE_ACRYLIC_100__BR-100230-101_RevB.STEP' \; -quit
find _zips -name 'BR-102922-998_RevB.step' -exec cp {} 'WTE2_FLANGE__BR-102922-998_RevB.step' \; -quit
find _zips -name 'BR-102922-002_RevB.step' -exec cp {} 'WTE2_FLANGECAP_2H__BR-102922-002_RevB.step' \; -quit
find _zips -name 'WTE2-P-END-CAP-R2.STEP' -exec cp {} 'WTE2_ENDCAP_ACRYLIC__WTE2-P-END-CAP-R2.STEP' \; -quit
find _zips -name 'WLP-M10-6.5MM-R1-PUBLIC.STEP' -exec cp {} 'WLP_M10_6P5__WLP-M10-6.5MM-R1-PUBLIC.STEP' \; -quit
find _zips -name 'WLP-M10-4.5MM-PUBLIC.step' -exec cp {} 'WLP_M10_4P5__WLP-M10-4.5MM-PUBLIC.step' \; -quit
find _zips -name 'WLP-M10-8.5MM-PUBLIC.step' -exec cp {} 'WLP_M10_8P5__WLP-M10-8.5MM-PUBLIC.step' \; -quit
find _zips -name 'WL-M10-NUT-PUBLIC.STEP' -exec cp {} 'WL_M10_NUT__WL-M10-NUT-PUBLIC.STEP' \; -quit
find _zips -name 'WL-M10-BLANK-PUBLIC.STEP' -exec cp {} 'WL_M10_BLANK__WL-M10-BLANK-PUBLIC.STEP' \; -quit
find _zips -name 'VENT-M10-R1-RP.STEP' -exec cp {} 'VENT_M10__VENT-M10-R1-RP.STEP' \; -quit
find _zips -name 'VENT-M10-PLUG-R1-RP.STEP' -exec cp {} 'VENT_M10_PLUG__VENT-M10-PLUG-R1-RP.STEP' \; -quit
find _zips -name 'SWITCH-M10-5A-R1-RP.STEP' -exec cp {} 'SWITCH_M10__SWITCH-M10-5A-R1-RP.STEP' \; -quit
find _zips -name 'BAR30-ASM-R2-PUBLIC.STEP' -exec cp {} 'BAR30__BAR30-ASM-R2-PUBLIC.STEP' \; -quit
find _zips -name 'BATTERY-LI-4S-18AH-R1.STEP' -exec cp {} 'BATTERY_4S_18AH__BATTERY-LI-4S-18AH-R1.STEP' \; -quit
find _zips -name 'LUMEN-ASM-R3-PUBLIC.STEP' -exec cp {} 'LUMEN__LUMEN-ASM-R3-PUBLIC.STEP' \; -quit
find _zips -name 'LOW-LIGHT-HD-USB-CAMERA-R1.STEP' -exec cp {} 'CAMERA_LOWLIGHT__LOW-LIGHT-HD-USB-CAMERA-R1.STEP' \; -quit
find _zips -name 'CAMTILT-P-LOW-LIGHT-HD-USB-R7.STEP' -exec cp {} 'CAMTILT_MOUNT__CAMTILT-P-LOW-LIGHT-HD-USB-R7.STEP' \; -quit
find _zips -name 'WL-11007-1_DVL.step' -exec cp {} 'DVL_A50__WL-11007-1_DVL.step' \; -quit
find _zips -name 'BESC30-R3.STEP' -exec cp {} 'BESC30__BESC30-R3.STEP' \; -quit
find _zips -name 'SOS-ASM-LEAK-SENSOR-R1.STEP' -exec cp {} 'LEAK_PROBE__SOS-ASM-LEAK-SENSOR-R1.STEP' \; -quit
find _zips -name 'ETRAY-ASM-TRAY-WITH-ELECTRONICS-R1.STEP' -exec cp {} 'REF_ETRAY__ETRAY-ASM-TRAY-WITH-ELECTRONICS-R1.STEP' \; -quit
find _zips -name 'NAVIGATOR-PCB-R1.STEP' -exec cp {} 'REF_NAVIGATOR__NAVIGATOR-PCB-R1.STEP' \; -quit
echo 'Pixhawk 6C Mini STEP: download Pixhawk6c-mini-3D-CAD.stp from https://docs.holybro.com/autopilot/pixhawk-6c-mini/download and save as vendor/PIXHAWK_6C_MINI__Pixhawk6c-mini-3D-CAD.stp'
# Verify against MANIFEST.tsv (first 16 hex of SHA-256)
cd "$(dirname "$0")/vendor" 2>/dev/null || cd ..
tail -n +2 MANIFEST.tsv | while IFS=$'\t' read -r key qty url src sha bytes; do
  f="${key}__${src}"; [ -f "$f" ] || { echo "MISSING $f"; continue; }
  h=$(sha256sum "$f" | cut -c1-16); [ "$h" = "$sha" ] && echo "OK   $f" || echo "DIFF $f (manifest $sha, file $h)"
done
