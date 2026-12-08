"""List holes (cylindrical faces parallel to an axis) by centre position.
Usage: python3 -I holes.py <step> <axis X|Y|Z> [rmin] [rmax]
Prints radius, centre (two in-plane coords), polar radius and angle, axial extent.
"""
import sys, math
from build123d import import_step, GeomType, Vector

path, ax = sys.argv[1], sys.argv[2].upper()
rmin = float(sys.argv[3]) if len(sys.argv) > 3 else 0
rmax = float(sys.argv[4]) if len(sys.argv) > 4 else 1e9
A = {"X": Vector(1, 0, 0), "Y": Vector(0, 1, 0), "Z": Vector(0, 0, 1)}[ax]
i0, i1 = {"X": (1, 2), "Y": (2, 0), "Z": (0, 1)}[ax]
k = {"X": 0, "Y": 1, "Z": 2}[ax]
shp = import_step(path)
seen = {}
for f in shp.faces():
    if f.geom_type != GeomType.CYLINDER:
        continue
    r = f.radius
    if not (rmin <= r <= rmax):
        continue
    a = f.axis_of_rotation
    if abs(abs(a.direction.dot(A)) - 1) > 1e-3:
        continue
    p = a.position
    c = [p.X, p.Y, p.Z]
    u, v = round(c[i0], 2), round(c[i1], 2)
    bb = f.bounding_box()
    lo, hi = [bb.min.X, bb.min.Y, bb.min.Z][k], [bb.max.X, bb.max.Y, bb.max.Z][k]
    key = (round(r, 2), u, v)
    if key in seen:
        seen[key] = (min(seen[key][0], lo), max(seen[key][1], hi))
    else:
        seen[key] = (lo, hi)
rows = []
for (r, u, v), (lo, hi) in seen.items():
    rho = math.hypot(u, v)
    ang = math.degrees(math.atan2(v, u)) % 360
    rows.append((round(rho, 2), round(ang, 1), r, u, v, round(lo, 2), round(hi, 2)))
for row in sorted(rows, key=lambda t: (t[0], t[1], t[2])):
    print("rho=%7.2f ang=%6.1f  r=%6.3f  c=(%8.2f,%8.2f)  ax:%7.2f..%7.2f" % row)
