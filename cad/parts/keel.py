"""Keel plate, HDPE 10 mm. (u, v) = (X, Z). Carries DVL bracket angle and down-camera clamp."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from params import *
from parts.profile2d import rrect, circ, plate

def holes():
    return [(111.0, -52.0), (111.0, -38.0),                       # keel angles to bulkhead
            (DCAM_X - 33.5, -106.0), (DCAM_X + 33.5, -106.0),     # down-cam clamp through-bolts
            (DVL_X - 12.5, -88.0), (DVL_X + 12.5, -88.0)]         # DVL bracket angle

def profile():
    x0, x1 = KEEL["x"]; z0, z1 = KEEL["z"]
    s = rrect(x0, x1, z0, z1, r=OUTER_FILLET)
    s -= rrect(120.0, 160.0, -82.0, -48.0, r=8)                   # lightening / flow window
    for (u, v) in holes():
        s -= circ(u, v, (6.3 if v == -88.0 else BOLT_HOLE_M5) / 2)    # DVL-angle bolts go into M5 heat-set inserts
    return s

def make():
    return plate(profile(), KEEL["t"])
