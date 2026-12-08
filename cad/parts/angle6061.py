"""6061-T6 equal angle 25 x 25 x 3 (EN 755-9), root fillet R3, drilled. Local: leg A along +X (in XZ),
leg B along +Y (in YZ), length along +Z. holes_a = [(x, z)], holes_b = [(y, z)]."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from build123d import BuildSketch, Polygon, fillet, extrude, Pos, Rot, Cylinder
A, T = 25.0, 3.0

def make(L, holes_a=(), holes_b=(), d=5.5):
    with BuildSketch() as s:
        Polygon((0, 0), (A, 0), (A, T), (T, T), (T, A), (0, A), align=None)
        v = [x for x in s.vertices() if abs(x.X - T) < 1e-6 and abs(x.Y - T) < 1e-6]
        fillet(v, 3.0)
    p = extrude(s.sketch, L)
    for (x, z) in holes_a:
        p -= Pos(x, T / 2, z) * Rot(90, 0, 0) * Cylinder(d / 2, 10)
    for (y, z) in holes_b:
        p -= Pos(T / 2, y, z) * Rot(0, 90, 0) * Cylinder(d / 2, 10)
    return p
