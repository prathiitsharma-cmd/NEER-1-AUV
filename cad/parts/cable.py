"""Cables as swept circular sections along filleted polylines (allowed simplification)."""
from build123d import FilletPolyline, Circle, Plane, sweep, BuildLine, BuildSketch, Vector

def cable(points, d, bend_r=None):
    pts = [Vector(*p) for p in points]
    r = bend_r or max(3 * d, 8.0)
    # clamp bend radius to half the shortest segment
    segs = [(pts[i + 1] - pts[i]).length for i in range(len(pts) - 1)]
    r = min(r, 0.45 * min(segs)) if len(pts) > 2 else r
    if len(pts) > 2:
        path = FilletPolyline(*pts, radius=r)
    else:
        from build123d import Line
        path = Line(pts[0], pts[1])
    t0 = (pts[1] - pts[0]).normalized()
    prof = Plane(origin=pts[0], z_dir=t0) * Circle(d / 2)
    return sweep(prof, path=path)
