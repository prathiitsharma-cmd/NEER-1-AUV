"""Down-camera pod tube (custom, D2): Blue Robotics BR-100230-101 Rev B cut to 60 mm and the cut end
re-machined to the vendor end profile. Built from the vendor STEP: keep X -30..0 (intact end),
mirror it about X = -30 to produce the re-machined end. Local axis X, X -60..0."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from lib import vendor_solids
from build123d import Box, Pos, Plane, mirror

def make():
    t = vendor_solids("WTE2_TUBE_ACRYLIC_100__BR-100230-101_RevB.STEP")[0]
    half = t & (Pos(-15.0, 0, 0) * Box(30.0, 80.0, 80.0))
    other = mirror(half, Plane.YZ.offset(-30.0))
    return half + other
