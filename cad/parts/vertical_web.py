"""Vertical-thruster web (4x), HDPE 16 mm. Carries T200 on its duct pad (4x M3 + M6), bolted to
side plate with 2x M5 into heat-set inserts. (u, v) = (X - web centre, Z). [D1]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from params import *
from parts.profile2d import rrect, circ, plate

def pad_holes():
    """T200 pad pattern in web coords. Thruster axis vertical, centre Z=62, nose down,
    local X (nose->exit) = +Z, pad hole local (x, y) -> (u = +-y, v = 62 + x + 10.69)."""
    return [(y, 62.0 + x - T200_BB_CX, d) for (x, y), d in
            [((T200_M6_X, 0.0), BOLT_HOLE_M6)] + [(p, BOLT_HOLE_M3) for p in T200_M3]]

def profile():
    s = rrect(-VWEB_HALF_X, VWEB_HALF_X, 30.0, VWEB_Z[1], r=6)
    for (u, v, d) in pad_holes():
        s -= circ(u, v, d / 2)
    for v in (37.0, 110.0):
        s -= circ(0.0, v, 6.4 / 2 - 0.1)     # heat-set insert bore M5 (6.3)
    return s

def make():
    return plate(profile(), VWEB_T)
