# NEER-1 · Open-Frame 8-Thruster AUV

![CAD](https://img.shields.io/badge/CAD-build123d%20%C2%B7%20OpenCascade-3a6fb7?style=flat-square)
![Challenge](https://img.shields.io/badge/AUV--IITB%20CAD%20Challenge-2026-f2b33d?style=flat-square)
![Round](https://img.shields.io/badge/shortlisted-Round%202-2f9e6b?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-lightgrey?style=flat-square)

An autonomous underwater vehicle for gate passage and visual inspection, designed by **Team Coco** for the **AUV-IITB CAD Design Challenge 2026** (IIT Bombay).

The whole vehicle is **CAD written as code**. Every dimension lives in one file, and changing it regenerates the assembly, the cut files, the checks and the engineering report.

**[At a glance](#at-a-glance)** · **[Views](#views)** · **[How the CAD works](#how-the-cad-works)** · **[Engineering](#engineering)** · **[Fabrication](#fabrication)** · **[Repository](#repository)** · **[Credits](#credits)**

![NEER-1 full assembly in CAD](images/00_cad_front_iso.jpg)
<p align="center"><sub>Full assembly, straight from the CAD model</sub></p>

---

## At a glance

<table>
<tr>
<td width="50%" valign="top">

| | |
|---|---|
| **Size** | 456 × 487 × 296 mm |
| **Mass** | 15.8 kg |
| **Net buoyancy** | +0.90 kg (fresh water) |
| **Stability** | 41 mm CB above CG |
| **Propulsion** | 8 × T200, full 6-DOF |
| **Thrust** | 11.3 kgf surge/sway · 18 kgf heave |
| **Energy** | 533 Wh in two pods |
| **Depth** | 10 m; seals rated 10× beyond |
| **Top speed** | ≈1.2 m/s (predicted) |

</td>
<td width="50%" valign="top"><img src="images/06_thrust_directions.jpg" alt="Thruster layout and thrust directions"><br><sub>Four thrusters vectored at 45° for surge and sway, four vertical for heave, roll and pitch</sub></td>
</tr>
</table>

## Views

<table>
<tr>
<td width="50%"><img src="images/00_cad_rear_iso.jpg" alt="Rear isometric, CAD"></td>
<td width="50%"><img src="images/05_exploded.jpg" alt="Exploded view"></td>
</tr>
<tr>
<td align="center"><sub>Rear isometric (CAD)</sub></td>
<td align="center"><sub>Exploded, along each part's real removal direction</sub></td>
</tr>
</table>

<table>
<tr>
<td width="33%"><img src="images/03_front.jpg" alt="Front view"></td>
<td width="33%"><img src="images/04_side.jpg" alt="Side view"></td>
<td width="33%"><img src="images/02_top.jpg" alt="Top view"></td>
</tr>
<tr>
<td align="center"><sub>Front</sub></td>
<td align="center"><sub>Side (starboard)</sub></td>
<td align="center"><sub>Top</sub></td>
</tr>
</table>

## How the CAD works

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#eaf1fb','primaryBorderColor':'#3a6fb7','primaryTextColor':'#1f2937','lineColor':'#57606a'}}}%%
flowchart LR
    P["params.py<br/>every dimension"] --> PT["parts/*.py<br/>2D profile → solid"]
    V["Vendor CAD<br/>fetch_vendor.sh"] --> A
    PT --> A["assembly.py<br/>places every part,<br/>fastener and cable"]
    A --> E["Exports<br/>STEP · GLB · DXF"]
    A --> C["Checks<br/>interference · mass ·<br/>loads · BOM"]
    C --> R["report/<br/>engineering report"]
```

Each plate is drawn once as a 2D profile. The same profile becomes both the 3D solid and the DXF cut file, so the model and the cut files can never disagree.

## Engineering

![Safety factors](images/chart_safety.png)

![Design iterations](images/chart_iterations.png)

- **Heat:** one aluminium bridge from the ESCs to the rear flange left them at 115 °C. A second bridge in thicker stock brings them to ≈64 °C in a 28 °C pool.
- **Buoyancy:** real fasteners and frame hardware pulled the first CAD down to +0.43 kg. Removing one ballast pair and enlarging the middle foam block brought it to +0.90 kg.

### Mass and stability

<table>
<tr>
<td width="55%"><img src="images/chart_mass.png" alt="Mass by group"></td>
<td width="45%"><img src="images/07_CG_CB.jpg" alt="Centre of gravity and buoyancy"></td>
</tr>
</table>

Batteries sit low and foam sits high, so the vehicle rights itself: 1.1 N·m of righting moment at 10° of heel.

<details>
<summary><b>Design changes from the frozen spec (click to expand)</b></summary>

<br>

| Change | Why |
|---|---|
| Thrusters bolt by their duct pads; the support decks were deleted | The T200 has no mounting holes on its motor end |
| Bulkhead pod holes got two keyways; pods turn 90° to come out | The vendor end caps have ears wider than the hole |
| Aluminium angles join the HDPE plates, with through-bolts and nylocs | Threads cannot be cut into HDPE plate edges |
| Four ballast plates instead of six | Real fastener mass; restores the buoyancy margin |
| Castellated aluminium ring for the heat path | Penetrator nuts cover the end cap's inner face |
| Down-camera and DVL moved 8 mm forward | Clamp bolts would hit the starboard pod cap |

The full list of 14 changes is in [`cad/DEVIATIONS.md`](cad/DEVIATIONS.md).

</details>

All calculations: [`report/02_engineering.md`](report/02_engineering.md) · mass properties: [`report/03_mass_properties.md`](report/03_mass_properties.md) · interference: [`report/04_interference_envelope.md`](report/04_interference_envelope.md)

## Fabrication

Every plate is waterjet-ready: 16 DXF files in HDPE and 6061 aluminium, plus a STEP file for each part we designed.

<p align="center"><img src="images/dxf_sheet.png" alt="DXF flat patterns" width="70%"></p>

Bill of materials: [`report/05_BOM.md`](report/05_BOM.md) · tolerances and fits: [`report/06_tolerances_fits.md`](report/06_tolerances_fits.md)

## Repository

```
cad/              the model: params.py, one file per part, assembly, checks, exports
report/           engineering report (6 parts) and BOM
out/dxf/          cut files for every plate
out/parts_step/   STEP file for every part we designed
images/           CAD views, renders and charts
fetch_vendor.sh   downloads the vendor CAD and checks each file
```

**Rebuild it**

```bash
pip install build123d bpy
./fetch_vendor.sh            # vendor CAD, verified by SHA-256
cd cad
python3 export.py glb && python3 export.py step && python3 export.py flats
python3 checks.py && python3 cablecheck.py && python3 massprops.py && python3 gaps.py
python3 calcs.py && python3 bom.py && python3 envelope.py && python3 report_gen.py
```

## Credits

**Team Coco**: [Prathit Sharma](https://github.com/prathiitsharma-cmd) and Aditya More. NEER-1 is a joint effort from both of us across design, analysis and documentation.

**Third-party CAD.** The thrusters, enclosures, penetrators, lights, cameras, sensors, batteries and ESCs are official models from **[Blue Robotics](https://bluerobotics.com)**. The flight controller is the **[Holybro](https://holybro.com) Pixhawk 6C Mini**, and the DVL is the **Water Linked A50**. They appear in the renders as supplied. Their files are not included in this repository; `fetch_vendor.sh` downloads them from the makers' sites. All rights in those models belong to their owners.

**License.** Our own code, parts and drawings are released under the [MIT License](LICENSE).
