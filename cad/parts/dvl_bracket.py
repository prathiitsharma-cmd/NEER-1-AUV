"""DVL A50 bracket, HDPE 10 mm horizontal plate (Z -118 to -108). (u, v) = (X, Y).
4x M3 counterbored on the DVL's Ø24.02 pattern (rotated 45 deg by the DVL placement)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from params import *
from parts.profile2d import rrect, circ, plate

def dvl_holes():
    return [(DVL_X + 12.0, DVL_Y), (DVL_X - 12.0, DVL_Y), (DVL_X, DVL_Y + 12.0), (DVL_X, DVL_Y - 12.0)]

def angle_holes():
    return [(DVL_X - 12.5, 18.0), (DVL_X + 12.5, 18.0)]

def profile():
    s = rrect(DVL_X - 28.0, DVL_X + 28.0, 6.0, 78.0, r=8)
    for (u, v) in dvl_holes():
        s -= circ(u, v, BOLT_HOLE_M3 / 2)
    for (u, v) in angle_holes():
        s -= circ(u, v, 6.3 / 2)          # M5 heat-set insert bore
    s -= circ(DVL_X, DVL_Y, 8.0)        # drain / weight
    return s

def make():
    from build123d import Pos, Cylinder
    p = plate(profile(), 10.0)
    for (u, v) in dvl_holes():           # counterbore for M3 head (Ø6.5 x 3) on the top face
        p -= Pos(u, v, 10.0 - 1.5) * Cylinder(3.25, 3.0)
    return p
