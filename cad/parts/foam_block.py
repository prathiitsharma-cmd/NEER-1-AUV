"""R-3318 syntactic-ish PU foam block (3x). CNC from 2.25" (57 mm) sheet, edges R3.
Hull saddle R59 (hull R57.15 + 1.85), rod holes Ø8.6, finger pockets behind handle slots."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from params import *
from build123d import Box, Cylinder, Pos, Rot, fillet, Axis, Align

def make(i):
    x0, x1 = FOAM_X[i]; z0, z1 = FOAM_Z
    b = Pos((x0 + x1) / 2, 0, (z0 + z1) / 2) * Box(x1 - x0, 2 * FOAM_Y, z1 - z0)
    b = fillet(b.edges().filter_by(Axis.Z) + b.edges().group_by(Axis.Z)[-1], FOAM_EDGE_R)
    if i == 1:   # [CALC] bridge the strap gaps above Z 112 (straps/fishplates/bolts end at Z 110): +0.36 L
        for sx in (1, -1):
            ext = Pos(sx * (x1 - 3.0 + 104.0) / 2, 0, (112.0 + z1) / 2) * Box(104.0 - x1 + 3.0, 2 * FOAM_Y, z1 - 112.0)
            ext = fillet(ext.edges().filter_by(Axis.Z).filter_by(lambda e: abs(e.center().X) > 100), FOAM_EDGE_R)
            b = b + ext
    b -= Pos(0, 0, HULL_Z) * Rot(0, 90, 0) * Cylinder(60.5, 600)   # clears dome-ring ears R59.18
    for x in ROD_X:
        if x0 < x < x1:
            b -= Pos(x, 0, ROD_Z) * Rot(90, 0, 0) * Cylinder(ROD_HOLE / 2, 300)
    for (a, c) in SIDE_HANDLE:                     # finger pockets 28 deep each side
        if x0 < (a + c) / 2 < x1:
            for sy in (1, -1):
                b -= Pos((a + c) / 2, sy * (FOAM_Y - 14.0), 103.0) * Box(c - a, 28.0, 30.0)
    if i == 1:   # reliefs: fishplate bolt nuts at the block ends, web screw heads
        for sx in (1, -1):
            for sy in (1, -1):
                b -= Pos(sx * 79.0, sy * 75.0, 101.0) * Box(12.0, 20.0, 22.0)
                b -= Pos(sx * 55.0, sy * (FOAM_Y - 4.0), 110.0) * Box(16.0, 10.0, 16.0)
    return b
