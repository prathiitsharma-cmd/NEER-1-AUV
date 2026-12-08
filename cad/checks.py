"""Interference + clearance check, envelope extents, mass properties vs budget.
Writes out/interference.json, out/massprops.json."""
import sys, os, json, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build123d import Compound, Vector, BoundBox
from lib import ROOT

OUT = os.path.join(ROOT, "out")

def base_name(n):
    # items from one vendor sub-assembly share a base name before '__' / '_s<idx>'
    if "__" in n:
        return n.split("__")[0]
    if n.startswith("T200_") and "_s" in n:
        return n.rsplit("_s", 1)[0]
    if n.startswith("JETSON_"):
        return "JETSON"
    return n

def stack_name(n):
    for suf in ("_washer2", "_washer", "_screw", "_nut"):
        if n.endswith(suf):
            return n[: -len(suf)]
    return None

THREADS = [  # (fastener-name fragment, part-name fragment) pairs whose overlap is intended thread / insert engagement
    ("PAD_", "T200_"), ("_screw", "INSERT"), ("INSERT", "SIDE_PLATE"), ("INSERT", "WEB_"), ("INSERT", "LIGHT_BRKT"), ("INSERT", "ARM_"),
    ("INSERT", "DVL_BRACKET"), ("INSERT", "TRAY"), ("WING_", "FOAM_ROD"), ("PEN_", "WLNUT"), ("BAR30", "WLNUT"), ("KILL_", "WLNUT"),
    ("VENT_", "WLNUT"), ("VENT_I120", "VENT_PLUG"), ("PEN_", "ENDCAP4"), ("POD_", "POD_"), ("DCAM_PEN", "DCAM_NUT"), ("DCAM_VENT", "DCAM_NUT"),
    ("DCAM_PEN", "DCAM_CAP"), ("DCAM_VENT", "DCAM_CAP"), ("CAP4_SCREW", "FLANGE4"), ("CAP4_SCREW", "ENDCAP4"), ("DOME4_SCREW", "FLANGE4"),
    ("DOME4_SCREW", "DOME4_RING"), ("BALLAST_", "BALLAST_"), ("DVL_SCREW", "DVL_A50"), ("THERMAL_BRIDGE_SCREW", "THERMAL_RING"),
    ("DCAM_WIN_SCREW", "DCAM_FLANGE"), ("DCAM_WIN_SCREW", "DCAM_WINDOW"), ("KILL_", "ENDCAP4"), ("VENT_", "ENDCAP4"), ("BAR30", "ENDCAP4"),
    ("TRAY_HANGER_SCREW", "FLANGE4"), ("PEN_", "ORING4"), ("_SCREW_", "POD_"), ("SCREW", "INSERT"), ("DCAM_NUT", "DCAM_CAP"), ("INSERT", "KEEL")]

def classify(a, b):
    na, nb = a.name, b.name
    for f, q in THREADS:
        if (f in na and q in nb) or (f in nb and q in na):
            return "thread/insert engagement (intended)"
    if na.startswith("CABLE_") and nb.startswith("CABLE_") and ("HARNESS" in na or "HARNESS" in nb):
        return "harness join / breakout (intended)"
    if na.endswith("_TAIL") and nb.endswith("_TAIL"):
        return "tails inside 20 mm breakout boot (intended; centre-line clearance checked in cablecheck.py)"
    if na.startswith("ORING") or nb.startswith("ORING"):
        return "O-ring squeeze (intended)"
    if na.startswith("LINER") or nb.startswith("LINER"):
        return "liner compression (intended)"
    return "CLASH"

def ivol(a, b):
    for op in (lambda: a & b, lambda: b & a, lambda: a.intersect(b)):
        try:
            r = op()
        except Exception:
            continue
        if r is None:
            return 0.0
        try:
            return float(r.volume)
        except Exception:
            try:
                return float(sum(s.volume for s in r))
            except Exception:
                continue
    return -1.0

def run(R, tol=0.5, only=None):
    t0 = time.time()
    items = [it for it in R]
    bbs = [it.shape.bounding_box() for it in items]
    res = []
    n = len(items)
    pairs = 0
    for i in range(n):
        for j in range(i + 1, n):
            a, b = bbs[i], bbs[j]
            if (a.min.X > b.max.X + tol or b.min.X > a.max.X + tol or a.min.Y > b.max.Y + tol or b.min.Y > a.max.Y + tol
                    or a.min.Z > b.max.Z + tol or b.min.Z > a.max.Z + tol):
                continue
            A, B = items[i], items[j]
            if only and not (only(A.name) or only(B.name)):
                continue
            if base_name(A.name) == base_name(B.name):
                continue
            if stack_name(A.name) and stack_name(A.name) == stack_name(B.name):
                continue
            pairs += 1
            v = ivol(A.proxy or A.shape, B.proxy or B.shape)
            if v > 1.0 or v < 0:
                res.append(dict(a=A.name, b=B.name, vol_mm3=round(v, 1), kind=classify(A, B)))
    print(f"checked {pairs} bbox-overlapping pairs in {time.time() - t0:.0f}s")
    return res

def gaps(R, names_a, names_b):
    """Minimum distance between named items (for the <1 mm gap report)."""
    out = []
    by = {it.name: it for it in R}
    for a in names_a:
        for b in names_b:
            if a in by and b in by:
                d = by[a].shape.distance_to(by[b].shape)
                out.append((a, b, round(d, 2)))
    return out

if __name__ == "__main__":
    from assembly import build
    R = build()
    only = (lambda n: n.startswith("CABLE_")) if "cables" in sys.argv[1:] else None
    res = run(R, only=only)
    if only:   # merge with the last full run for the non-cable pairs
        prev = [r for r in json.load(open(os.path.join(OUT, "interference_full.json"))) if not (r["a"].startswith("CABLE_") or r["b"].startswith("CABLE_"))]
        res = prev + res
    else:
        json.dump(res, open(os.path.join(OUT, "interference_full.json"), "w"), indent=1)
    clashes = [r for r in res if r["kind"] == "CLASH"]
    json.dump(res, open(os.path.join(OUT, "interference.json"), "w"), indent=1)
    print(len(res), "overlaps;", len(clashes), "CLASH")
    for r in sorted(clashes, key=lambda r: -r["vol_mm3"]):
        print(f"  {r['vol_mm3']:10.1f}  {r['a']}  <->  {r['b']}")
