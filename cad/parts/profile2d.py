"""2D profile primitives (XY plane) for router/waterjet parts. All inside corners >= cutter R3."""
from build123d import (BuildSketch, Polygon, Rectangle, RectangleRounded, Circle, SlotCenterToCenter,
                       Locations, Mode, fillet, Sketch, extrude, Plane, Vector)

def poly(pts, r=0.0):
    with BuildSketch() as s:
        Polygon(*pts, align=None)
        if r:
            fillet(s.vertices(), r)
    return s.sketch

def rrect(x0, x1, y0, y1, r=3.0):
    w, h = x1 - x0, y1 - y0
    with BuildSketch() as s:
        with Locations(((x0 + x1) / 2, (y0 + y1) / 2)):
            if r > 0:
                RectangleRounded(w, h, min(r, w / 2 - 0.01, h / 2 - 0.01))
            else:
                Rectangle(w, h)
    return s.sketch

def circ(x, y, r):
    with BuildSketch() as s:
        with Locations((x, y)):
            Circle(r)
    return s.sketch

def slot(x0, x1, y, w):
    """Horizontal slot with full-radius ends, extents x0..x1."""
    with BuildSketch() as s:
        with Locations(((x0 + x1) / 2, y)):
            SlotCenterToCenter(x1 - x0 - w, w)
    return s.sketch

def plate(profile, t):
    return extrude(profile, t)
