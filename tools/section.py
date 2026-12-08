"""Section STEP files through a plane and plot the cut outlines (one colour per solid).
Usage: python3 -I section.py out.png PLANE OFFSET [xlim0,xlim1,ylim0,ylim1|-] step[:dx,dy,dz[:rx,ry,rz]] ...
PLANE in XZ, XY, YZ.  Rotation is applied before translation.
"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from build123d import import_step, Plane, Pos, Rot, Face

out, pl, off, lim = sys.argv[1], sys.argv[2].upper(), float(sys.argv[3]), sys.argv[4]
P = {"XZ": Plane.XZ, "XY": Plane.XY, "YZ": Plane.YZ}[pl].offset(off)
idx = {"XZ": (0, 2), "XY": (0, 1), "YZ": (1, 2)}[pl]
big = Face.make_rect(3000, 3000, P)
fig, ax = plt.subplots(figsize=(14, 9))
cols = plt.rcParams["axes.prop_cycle"].by_key()["color"]
k = 0
for spec in sys.argv[5:]:
    parts = spec.split(":")
    shp = import_step(parts[0])
    if len(parts) > 2 and parts[2]:
        shp = Rot(*[float(v) for v in parts[2].split(",")]) * shp
    if len(parts) > 1 and parts[1]:
        shp = Pos(*[float(v) for v in parts[1].split(",")]) * shp
    for i, s in enumerate(shp.solids()):
        bb = s.bounding_box()
        print(f"{parts[0].split('/')[-1]} s{i}: min({bb.min.X:.2f},{bb.min.Y:.2f},{bb.min.Z:.2f}) "
              f"max({bb.max.X:.2f},{bb.max.Y:.2f},{bb.max.Z:.2f}) V={s.volume/1000:.3f}cm3")
        c = cols[k % len(cols)]
        k += 1
        try:
            cut = s.intersect(big)
        except Exception:
            continue
        if cut is None:
            continue
        for e in cut.edges():
            pts = [e.position_at(t / 40) for t in range(41)]
            ax.plot([[p.X, p.Y, p.Z][idx[0]] for p in pts], [[p.X, p.Y, p.Z][idx[1]] for p in pts], color=c, lw=0.9)
if lim != "-":
    a = [float(v) for v in lim.split(",")]
    ax.set_xlim(a[0], a[1]); ax.set_ylim(a[2], a[3])
ax.set_aspect("equal")
ax.minorticks_on()
ax.grid(True, lw=0.35)
ax.grid(True, which="minor", lw=0.12)
fig.savefig(out, dpi=110, bbox_inches="tight")
print("wrote", out)
