"""Deep probe of a STEP: planar faces normal to a chosen axis (position, area),
sphere faces (radius, centre), cylinders (radius, axis position, axial extent).
Usage: python3 -I probe.py <step> <axis: X|Y|Z>
"""
import sys
from collections import defaultdict
from build123d import import_step, GeomType, Vector

path, ax = sys.argv[1], sys.argv[2].upper()
A = {"X": Vector(1, 0, 0), "Y": Vector(0, 1, 0), "Z": Vector(0, 0, 1)}[ax]
comp = {"X": 0, "Y": 1, "Z": 2}[ax]
shp = import_step(path)
planes = defaultdict(float)
cyl = defaultdict(lambda: [1e9, -1e9, 0])
for f in shp.faces():
    gt = f.geom_type
    if gt == GeomType.PLANE:
        n = f.normal_at()
        if abs(abs(n.dot(A)) - 1) < 1e-3:
            c = f.center()
            planes[round([c.X, c.Y, c.Z][comp], 2)] += f.area
    elif gt == GeomType.SPHERE:
        print(f"SPHERE r={f.radius:.3f} centre~{f.center()} area={f.area:.0f}")
    elif gt == GeomType.CYLINDER:
        try:
            axo = f.axis_of_rotation
            d = axo.direction
            p = axo.position
            off = p - A * p.dot(A)
            key = (round(f.radius, 3), round(abs(d.dot(A)), 2), round(off.length, 2))
            bb = f.bounding_box()
            lo, hi = [bb.min.X, bb.min.Y, bb.min.Z][comp], [bb.max.X, bb.max.Y, bb.max.Z][comp]
            e = cyl[key]
            e[0] = min(e[0], lo); e[1] = max(e[1], hi); e[2] += 1
        except Exception:
            pass
    elif gt in (GeomType.CONE, GeomType.TORUS):
        bb = f.bounding_box()
        print(f"{gt.name} bbox {bb.min} -> {bb.max}")
print("PLANES normal to", ax)
for k in sorted(planes):
    print(f"  {ax}={k:9.2f}  area={planes[k]:9.1f}")
print("CYLINDERS (r, |cos axis|, axis offset from origin) -> extent along axis, count")
for k in sorted(cyl):
    lo, hi, n = cyl[k]
    print(f"  r={k[0]:8.3f} par={k[1]} off={k[2]:7.2f}  {ax}:{lo:8.2f}..{hi:8.2f} n={n}")
