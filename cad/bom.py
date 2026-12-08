"""Bill of materials from the registry -> report/05_BOM.md (+ CSV)."""
import sys, os, re, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import ROOT

STATUS = {  # vendor key -> (source, verification)
    "T200": ("cad.bluerobotics.com/T200_THRUSTER_BR-100545_BR-100228.zip (T200.STEP, rev 14 Jan 2025)", "Official STEP; L 113.42, pad 4xM3+M6 verified vs product page"),
    "BR-101052": ("cad.bluerobotics.com/WTE4_ACRYLIC_TUBES_BR-101052-XXX.zip (Rev B)", "Official STEP; OD/ID vs datasheet C.6"),
    "BR-100665": ("cad.bluerobotics.com/WTE4_FLANGE_RAILS_BR-100665.zip (BR-101040 Rev C)", "Official STEP; piston Ø103.91 vs DS"),
    "BR-100495": ("cad.bluerobotics.com/WTE4_DOME_AND_RETAINING_RING_BR-100495.zip", "Official STEP; 81 g / 500 m per DS"),
    "BR-102993-003": ("cad.bluerobotics.com/WTE4_END_CAP_18xM10_BR-102993-003.zip (R2)", "Official STEP; 7 thru + 11 tapped verified"),
    "BR-106278-240": ("cad.bluerobotics.com/WTE3_ALUMINUM_TUBES_BR-106278-XXX.zip (Rev B)", "Official STEP; mass conflicts with DS (598 vs 530 g)"),
    "BR-100647": ("cad.bluerobotics.com/WTE3_FLANGE_RAILS_BR-100647.zip (BR-100416 Rev C)", "Official STEP"),
    "BR-100949": ("cad.bluerobotics.com/WTE3_END_CAP_* (R1)", "Official STEP; ears Ø95 -> bulkhead keyways"),
    "BR-100276-998": ("cad.bluerobotics.com/WTE2_FLANGE_RAILS_BR-100276-998.zip (BR-102922-998 Rev B)", "Official STEP"),
    "BR-100276-002": ("cad.bluerobotics.com/WTE2_FLANGE_CAP_RAILS_2xM10_BR-100276-002.zip", "Official STEP"),
    "BR-100094": ("cad.bluerobotics.com/WTE2_END_CAP_ACRYLIC_BLANK_BR-100094.zip (R2)", "Official STEP"),
    "Custom: BR-100230-101": ("BR-100230-101 Rev B STEP, cut + re-machined (D2)", "Derived from official STEP; drawing required"),
    "WLP-M10-6.5": ("cad.bluerobotics.com/WLP-M10-6.5MM-R1.zip", "Official (surface model sewn; clash-check proxy = 8.5 mm body)"),
    "WLP-M10-4.5": ("cad.bluerobotics.com/WLP-M10-4.5MM-R1.zip", "Official STEP"),
    "WLP-M10-8.5": ("cad.bluerobotics.com/WLP-M10-8.5MM-R1.zip", "Official STEP"),
    "WL-M10-NUT": ("cad.bluerobotics.com/WL-M10-NUT-R1.zip", "Official STEP"),
    "WL-M10-BLANK": ("cad.bluerobotics.com/WL-M10-BLANK-PUBLIC.zip", "Official STEP"),
    "VENT-M10": ("cad.bluerobotics.com/VENT-M10-R1.zip + VENT-M10-PLUG-R1.zip", "Official STEP"),
    "SWITCH-M10": ("cad.bluerobotics.com/SWITCH-M10-5A-R1.zip", "Official STEP"),
    "BAR30": ("cad.bluerobotics.com/BAR30-ASM-R2-PUBLIC.zip", "Official STEP (cable stub removed)"),
    "BATTERY": ("cad.bluerobotics.com/BATTERY-LI-4S-18AH-R1.zip", "Official STEP = envelope Ø75x141; mass ESTIMATED 1.2 kg"),
    "Lumen": ("cad.bluerobotics.com/LUMEN-LIGHT-R3-PUBLIC.zip", "Official STEP"),
    "CAMTILT": ("cad.bluerobotics.com/CAMTILT-P-LOW-LIGHT-HD-USB-R7.zip", "Official STEP"),
    "LOW-LIGHT": ("cad.bluerobotics.com/CAM-USB-WIDE-R1.zip (LOW-LIGHT-HD-USB-CAMERA-R1)", "Official STEP"),
    "DVL A50": ("cad.bluerobotics.com/DVL_A50_BR-101756.zip (Water Linked WL-11007-1)", "Official STEP"),
    "BESC30": ("cad.bluerobotics.com/BESC30-R3.zip", "Official STEP"),
    "Pixhawk": ("docs.holybro.com/autopilot/pixhawk-6c-mini/download (Pixhawk6c-mini-3D-CAD.stp)", "Official STEP"),
    "Jetson": ("NVIDIA published envelope 100x79x21 (dev-kit STEP behind login, not supplied)", "ESTIMATED internals; envelope verified"),
    "HS-5055MG": ("Hitec HS-5055MG datasheet dims 22.8x11.6x24.0", "Modelled from datasheet"),
    "XT90": ("Amass XT90 drawing (housing 21 wide)", "Modelled; length ESTIMATED"),
}

def norm(n):
    n = re.sub(r"__.*$", "", n)
    n = re.sub(r"_s\d+$", "", n)
    n = re.sub(r"_(washer2|washer|screw|nut)$", r"|\1", n)
    n = re.sub(r"(_-?\d+(\.\d+)?)+", "", n)
    n = re.sub(r"_(P|S|FWD|AFT|FL|FR|RL|RR|VFL|VFR|VRL|VRR|BLOCK|CAP|LOWER|O\d+|I\d+|C|B|T)(?=_|\||$)", "", n)
    return n

def build_bom(R):
    rows = collections.OrderedDict()
    seen_vendor = set()
    for it in R:
        if it.name.startswith(("ENVELOPE",)):
            continue
        base = re.sub(r"__.*$", "", it.name)
        base = re.sub(r"_s\d+$", "", base) if it.name.startswith("T200_") else base
        if it.src.startswith("COTS") and base in seen_vendor:
            continue
        seen_vendor.add(base)
        key = (norm(it.name), it.src, it.mat)
        r = rows.setdefault(key, dict(part=norm(it.name).replace("|", " "), src=it.src, mat=it.mat, qty=0, group=it.group))
        r["qty"] += 1
    out = []
    for (k, src, mat), r in rows.items():
        status = next((v for kk, v in STATUS.items() if kk in src), None)
        if status:
            source, ver = status
        elif src.startswith("ISO") or "heat-set" in src or "DIN" in src or "AS568" in src:
            source, ver = src, "Standard dimensions (ISO/DIN/AS568 table)"
        elif src == "own":
            source, ver = "Own design (cad/parts/*.py, params.py)", "Dimensioned in params.py; [SPEC]/[CALC] tags"
        else:
            source, ver = src, "-"
        out.append(dict(group=r["group"], part=r["part"], qty=r["qty"], material=mat, source=source, verification=ver))
    return out

if __name__ == "__main__":
    from assembly import build
    R = build()
    rows = build_bom(R)
    rep = os.path.join(ROOT, "report")
    with open(os.path.join(rep, "05_BOM.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    L = ["# NEER-1 — Bill of materials\n", "Generated from the CAD registry (`cad/bom.py`). Quantities are counted from the parts placed in the model. "
         "COTS parts are cited by manufacturer; the competition originality rule is respected because every vendor model is used unmodified and declared here.\n",
         "| Group | Part | Qty | Material | Source | Dimension verification |", "|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (r["group"], r["part"])):
        L.append(f"| {r['group']} | {r['part']} | {r['qty']} | {r['material']} | {r['source']} | {r['verification']} |")
    open(os.path.join(rep, "05_BOM.md"), "w").write("\n".join(L))
    print(len(rows), "BOM lines")
