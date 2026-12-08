"""Hull strap (2x), HDPE 10 mm: bridges the U-saddle above the hull. (u, v) = (Y, Z)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from params import *
from parts.profile2d import rrect, circ, plate

def profile():
    s = rrect(-STRAP_Y, STRAP_Y, STRAP_Z[0], STRAP_Z[1], r=4)
    s -= circ(0.0, HULL_Z, BULK_SADDLE_R)
    for sy in (1, -1):
        s -= circ(sy * 75.0, 101.0, BOLT_HOLE_M4 / 2)
    return s

def make():
    return plate(profile(), T_PLATE)
