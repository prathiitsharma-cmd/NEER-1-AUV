"""Lumen light clamp (2 sets): HDPE lower block (Z 37-64) + cap (Z 64-88), 26 thick along X (180-206).
Profile (u, v) = (|Y|, Z), port-side; starboard is mirrored. Saddle R16.5 (Lumen Ø31.97 + 0.5 tape),
rib slot for the Lumen's 10 mm rib turned outboard. Lower block: 2x M5 heat-set inserts into side plate."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from params import *
from parts.profile2d import rrect, circ, plate
from build123d import Box, Pos, Rot, Cylinder
T = 26.0

def profile(half):
    y0 = SIDE_Y_OUT
    if half == "lower":
        s = rrect(y0, 192.0, 37.0, LIGHT_Z, r=3)
    else:
        s = rrect(134.0, 192.0, LIGHT_Z, 88.0, r=3)
    s -= circ(LIGHT_Y, LIGHT_Z, 16.5)
    s -= rrect(LIGHT_Y + 13.0, LIGHT_Y + 21.5, LIGHT_Z - 5.5, LIGHT_Z + 5.5, r=0)
    return s

def make(half, side="P"):
    """side P / S: the lower block is handed (pocket over the corner-arm pad-screw heads on its aft face,
    world X 184-198, |Y| 142-167, Z 36-44). P is placed with local z = X - 184, S with local z = 210 - X."""
    p = plate(profile(half), T)
    for y in (139.5, 186.5):                       # 2x M4 clamp bolts, vertical (lower block: M4 insert bore 5.5)
        p -= Pos(y, 62.0, T / 2) * Rot(90, 0, 0) * Cylinder((5.5 if half == "lower" else BOLT_HOLE_M4) / 2, 80)
    if half == "lower":                            # heat-set insert bores M5 into the Y=130 face
        for xl in (6.0, 20.0):                     # M4 heat-set insert bores (5.5) at world X 190 / 204
            p -= Pos(SIDE_Y_OUT + 5.0, 48.0, xl) * Rot(0, 90, 0) * Cylinder(2.75, 10.0)
        zc = 7.0 if side == "P" else T - 7.0
        p -= Pos(154.5, 40.0, zc) * Box(25.0, 8.0, 14.0)
    return p
