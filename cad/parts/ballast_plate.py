"""SS316 trim ballast plate 38 x 15 x 44 (200.4 g), M5 tapped through (bolt from inside via side-plate slot)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from build123d import Box, Cylinder, Pos, Rot, fillet, chamfer, Axis

def make():
    b = Box(38.0, 15.0, 44.0)
    b = fillet(b.edges().filter_by(Axis.Y), 3.0)
    b = chamfer(b.edges().group_by(Axis.Y)[-1], 0.6)
    return b - Pos(0, 0, -2.5) * Rot(90, 0, 0) * Cylinder(2.1, 20)   # M5 tap drill 4.2
