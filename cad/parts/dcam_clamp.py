"""Down-camera pod clamp: HDPE block + cap, 20 mm thick (Z -112 to -92), split at Y = DCAM_Y.
(u, v) = (X, Y). Saddle R30.5 = tube R29 + 1.5 EPDM liner. Through-bolts M5 along Y via the keel."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from params import *
from parts.profile2d import rrect, circ, plate
from build123d import Pos, Rot, Cylinder
T = 20.0
X0, X1 = DCAM_X - 38.0, DCAM_X + 38.0

def profile(half):
    if half == "block":
        s = rrect(X0, X1, DCAM_Y, -5.5, r=4)
    else:
        s = rrect(X0, X1, DCAM_Y - 35.0, DCAM_Y, r=4)
    return s - circ(DCAM_X, DCAM_Y, 30.5)

def make(half):
    p = plate(profile(half), T)
    for x in (DCAM_X - 33.5, DCAM_X + 33.5):
        p -= Pos(x, DCAM_Y, T / 2) * Rot(90, 0, 0) * Cylinder(BOLT_HOLE_M5 / 2, 120)
    return p
