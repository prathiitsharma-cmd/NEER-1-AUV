"""Bulkhead (2x), HDPE 10 mm. Profile coords (u, v) = (Y, Z). Front carries keel-angle holes."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from params import *
from parts.profile2d import poly, rrect, circ, plate
from build123d import fillet

def profile(front=True):
    y, (z0, z1) = SIDE_Y_IN, BULK_Z
    s = rrect(-y, y, z0, z1, r=OUTER_FILLET)
    s -= circ(0.0, HULL_Z, BULK_SADDLE_R)
    s -= rrect(-BULK_SADDLE_R, BULK_SADDLE_R, HULL_Z, z1 + 5.0, r=0)
    for sy in (1, -1):
        s -= circ(sy * POD_Y, POD_Z, BULK_BATT_R)
        s -= rrect(sy * POD_Y - 49.0, sy * POD_Y + 49.0, POD_Z - 13.0, POD_Z + 13.0, r=3)   # [CALC] keyway for 3" cap ears (Ø95)
        a, b = BULK_WIN_Y
        lo, hi = (a, b) if sy > 0 else (-b, -a)
        s -= rrect(lo, hi, *BULK_WIN_Z, r=8)
        for z in ANGLE_Z:
            s -= circ(sy * 108.5, z, BOLT_HOLE_M5 / 2)
        s -= circ(sy * 75.0, 84.5, BOLT_HOLE_M4 / 2)          # strap fishplate bolts
        if front:
            s -= circ(sy * 19.0, -52.0, BOLT_HOLE_M5 / 2)     # keel angles
            s -= circ(sy * 19.0, -38.0, BOLT_HOLE_M5 / 2)
    # round the saddle mouth corners (open top) R3
    return s

def make(front=True):
    return plate(profile(front), T_PLATE)
