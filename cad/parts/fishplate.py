"""6061-T6 fishplate 3 mm joining hull strap to bulkhead horn (4x). (u, v) = (Y, Z)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from params import *
from parts.profile2d import rrect, circ, plate

def profile():
    s = rrect(65.0, 85.0, 78.0, 108.0, r=3)
    s -= circ(75.0, 84.5, BOLT_HOLE_M4 / 2)
    s -= circ(75.0, 101.0, BOLT_HOLE_M4 / 2)
    return s

def make():
    return plate(profile(), 3.0)
