"""EPDM 60A liner strips (rings) between HDPE and tubes. Axis along local Z."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from build123d import Cylinder

def ring(ri, ro, w):
    return Cylinder(ro, w) - Cylinder(ri, w)
