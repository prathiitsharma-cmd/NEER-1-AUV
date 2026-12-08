"""Measured clearances between neighbouring parts that are NOT bolted together (moving/removable or near-miss)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import ROOT

PAIRS = [
    ("ARM_FL", "T200_FL__T200_BODY", "corner arm to duct outside the pad (pad face is the bolted contact)"),
    ("WEB_VFL", "T200_VFL__T200_BODY", "web to duct outside the pad"),
    ("FOAM_MID", "SIDE_PLATE_P", "foam block to side plate (spec 1 mm)"),
    ("FOAM_FWD", "DOME4_RING", "foam saddle to dome-ring ears"),
    ("FOAM_MID", "HULL_TUBE", "foam saddle to hull"),
    ("HULL_TUBE", "BULKHEAD_FWD", "hull to saddle (liner fills)"),
    ("POD_P_TUBE", "BULKHEAD_FWD", "pod to bulkhead hole (liner fills)"),
    ("POD_P_CAP_FWD", "BULKHEAD_FWD", "pod cap ears to keyed hole"),
    ("TRAY", "HULL_TUBE", "electronics tray to hull bore (removable)"),
    ("JETSON_PCB", "HULL_TUBE", "Jetson to hull bore"),
    ("XT90_20.0", "HULL_TUBE", "XT90 to hull bore"),
    ("TILT_SERVO", "HULL_TUBE", "tilt servo to hull bore"),
    ("FWD_CAMERA__PCB", "DOME4", "camera to dome"),
    ("THERMAL_RING", "FLANGE4_AFT", "ring OD to flange bore (contact by design)"),
    ("T200_VFL__T200_BODY", "T200_VRL__T200_BODY", "adjacent vertical thrusters"),
    ("T200_FL__T200_BODY", "LIGHT_BRKT_P_LOWER", "thruster to light clamp"),
    ("LIGHT_BRKT_P_LOWER", "ARM_FL", "light clamp to corner arm"),
    ("DCAM_CLAMP_BLOCK", "POD_S_CAP_FWD", "down-cam clamp to stbd pod cap"),
    ("DVL_BRACKET", "POD_P_CAP_FWD", "DVL bracket to port pod cap"),
    ("DVL_A50__PEEK", "KEEL", "DVL to keel"),
    ("WING_20.0_1", "WEB_VFL", "foam-rod wing nut to thruster web"),
    ("BALLAST_P_78.0", "BH_SP_FWD_1_-136.0_screw", "ballast plate to angle bolt head"),
    ("HARNESS_P", "BULKHEAD_AFT", "harness to bulkhead window"),
    ("HARNESS_P", "POD_P_TUBE", "harness to pod"),
]

if __name__ == "__main__":
    from assembly import build
    R = build()
    by = {i.name: i for i in R}
    out = []
    for a, b, note in PAIRS:
        A = by.get(a) or by.get("CABLE_" + a); B = by.get(b) or by.get("CABLE_" + b)
        if not A or not B:
            out.append((a, b, None, note + " (name not found)")); continue
        try:
            d = (A.proxy or A.shape).distance_to(B.proxy or B.shape)
        except Exception as e:
            d = None
        out.append((a, b, None if d is None else round(d, 2), note))
        print(a, b, d)
    json.dump(out, open(os.path.join(ROOT, "out", "gaps.json"), "w"), indent=1)
