"""Side plate (2x, mirror-identical), HDPE 10 mm. Profile coords (u, v) = (X, Z)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from params import *
from parts.profile2d import poly, rrect, circ, slot, plate

# bolt-hole stations (u, v, dia)
def holes():
    h = []
    for x in (110.0, -110.0):                         # bulkhead angles [CALC]
        for z in ANGLE_Z:
            h.append((x, z, BOLT_HOLE_M5))
    for x in ROD_X:                                   # foam rods
        h.append((x, ROD_Z, ROD_HOLE))
    for x in (55.0, -55.0):                           # vertical-thruster webs (M5 into heat-set inserts)
        h += [(x, 37.0, BOLT_HOLE_M5), (x, 110.0, BOLT_HOLE_M5)]
    for x in (135.5, 162.5, -135.5, -162.5):          # corner-arm angles
        h += [(x, 48.0, BOLT_HOLE_M5)]
    h += [(190.0, 48.0, BOLT_HOLE_M4), (204.0, 48.0, BOLT_HOLE_M4)]   # light bracket (front only)
    return h

def profile():
    X, W = SIDE_LOW_X, SIDE_WING_X
    z0, z1, z2 = SIDE_LOW_Z0, SIDE_LOW_Z1, SIDE_WING_Z1
    outer = poly([(-X, z0), (X, z0), (X, z1), (W, z1), (W, z2), (-W, z2), (-W, z1), (-X, z1)], r=0)
    from build123d import fillet as _f
    # round convex corners R8, concave R6 (stress relief, > cutter R3)
    vs = outer.vertices()
    outer = _f(vs, OUTER_FILLET)
    s = outer
    for (a, b) in SIDE_LWIN:
        s -= rrect(a, b, *SIDE_LWIN_Z, r=8)
    s -= rrect(-SIDE_UWIN_X, SIDE_UWIN_X, 50.0, 98.0, r=8)        # [CALC] window Z45-103 -> 50-98
    for (a, b) in SIDE_HANDLE:
        s -= slot(a, b, sum(SIDE_HANDLE_Z) / 2, SIDE_HANDLE_Z[1] - SIDE_HANDLE_Z[0])
    s -= slot(0.0, 100.0, sum(SIDE_BALLAST_SLOT[1]) / 2, 6.0)       # [CALC] X 0-112 -> 0-100
    for (u, v, d) in holes():
        s -= circ(u, v, d / 2)
    return s

def make():
    return plate(profile(), T_PLATE)
