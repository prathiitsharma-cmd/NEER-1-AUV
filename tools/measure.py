"""Measure vendor STEP files: bbox, solids, volume, cylinder radii and hole-axis positions.
Usage: python3 -I measure.py <step> [<step> ...]
"""
import sys, json
from collections import Counter
from build123d import import_step, GeomType

def r3(v):
    return [round(v.X, 2), round(v.Y, 2), round(v.Z, 2)]

def measure(path):
    shp = import_step(path)
    solids = shp.solids()
    bb = shp.bounding_box()
    out = {
        "file": path.split("/")[-1],
        "n_solids": len(solids),
        "bbox_min": r3(bb.min), "bbox_max": r3(bb.max),
        "size": r3(bb.size),
        "volume_cm3": round(sum(s.volume for s in solids) / 1000, 2),
    }
    radii = Counter()
    axes = []
    for f in shp.faces():
        if f.geom_type == GeomType.CYLINDER:
            try:
                r = round(f.radius, 3)
                radii[r] += 1
                ax = f.axis_of_rotation if hasattr(f, "axis_of_rotation") else None
                if ax is not None:
                    axes.append((r, r3(ax.position), r3(ax.direction)))
            except Exception:
                pass
    out["cyl_radii_count"] = sorted(radii.items())
    out["axes"] = axes
    return out

if __name__ == "__main__":
    res = []
    for p in sys.argv[1:]:
        try:
            res.append(measure(p))
        except Exception as e:
            res.append({"file": p, "error": repr(e)})
    print(json.dumps(res, indent=1))
