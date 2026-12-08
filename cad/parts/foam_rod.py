"""Foam retention rod: PA6 (nylon) Ø8 threaded M8 x 20 each end, 284 long; DIN 315 M8 wing nut."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from build123d import Cylinder, Pos, Rot, chamfer, Axis, Box, fillet, Sphere
L = 284.0

def rod():
    r = Cylinder(4.0, L)
    return chamfer(r.edges().filter_by(lambda e: True).group_by(Axis.Z)[0] + r.edges().group_by(Axis.Z)[-1], 0.8)

def wing_nut():
    """DIN 315 M8 (wing span e=39, height h=20, hub d=16, m=10): hub along local Z, wings in XZ."""
    hub = Pos(0, 0, 5.0) * Cylinder(8.0, 10.0)
    hub = chamfer(hub.edges().group_by(Axis.Z)[-1], 1.0)
    w = Pos(0, 0, 10.0) * Box(39.0, 3.0, 12.0)
    w = fillet(w.edges().filter_by(Axis.Y), 2.5)
    n = hub + w
    return n - Cylinder(3.4, 50)
