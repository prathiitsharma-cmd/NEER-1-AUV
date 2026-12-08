"""Overall envelope of the assembled vehicle (every item, cables and fasteners included) -> out/envelope.json."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assembly import build
from export import OUT
R = build()
lo = [1e9] * 3; hi = [-1e9] * 3
for it in R:
    bb = it.shape.bounding_box(optimal=True)
    for i, (a, b) in enumerate(((bb.min.X, bb.max.X), (bb.min.Y, bb.max.Y), (bb.min.Z, bb.max.Z))):
        lo[i] = min(lo[i], a); hi[i] = max(hi[i], b)
ext = [round(h - l, 1) for l, h in zip(lo, hi)]
json.dump(dict(min=[round(v, 2) for v in lo], max=[round(v, 2) for v in hi], extent_mm=ext), open(os.path.join(OUT, "envelope.json"), "w"), indent=1)
print(ext)
