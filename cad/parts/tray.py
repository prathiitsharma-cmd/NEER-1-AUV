"""Electronics tray parts.
 - tray plate: HDPE 6 mm, X -104.65..140 (85 wide) + tongue to 176 (60 wide) through the front flange bore
 - tray hanger: 6061 3 mm crescent bolted to rear flange inner face (2x M3 at 225/315 deg? -> uses 270 deg tap)
 - heat spreader: 6061 3 mm over 8 ESCs
 - thermal bridge + split ring: 6061, ring in rear flange bore, 11 cable notches (D3)."""
import sys, os
from math import cos, sin, radians
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from params import *
from parts.profile2d import rrect, circ, plate, poly
from build123d import Cylinder, Box, Pos, Rot, fillet, Axis, BuildSketch, Circle, Mode, extrude, Locations, Rectangle

def tray_profile():
    s = rrect(TRAY_X[0], TRAY_X[1], -42.5, 42.5, r=6) + rrect(120.0, 176.0, -30.0, 30.0, r=6)
    for (x, y) in [(-60, 0), (60, 0)]:
        s -= rrect(x - 12, x + 12, -6, 6, r=3)                   # cable pass-throughs
    s -= rrect(125.0, 155.0, -18.0, 18.0, r=3)                  # tilt-mount clearance notch
    for x in (-100.0, -48.5, 3.0):                               # M3 heat-set insert bores (spreader screws)
        for y in (-40.1, 40.1):
            s -= circ(x, y, 2.0)
    return s

def tray():
    return plate(tray_profile(), TRAY_T)

def hanger_profile():
    """YZ crescent (u = Y, v = hull-local z), below the tray: fits Ø101.6 bore, clears cables above z=-20."""
    with BuildSketch() as s:
        Circle(50.3)
        with Locations((0, 20.0)):
            Rectangle(120, 100, mode=Mode.SUBTRACT)            # removes everything above v = -30 (no sliver at v = 50)
    sk = s.sketch
    sk -= circ(0.0, -47.0, BOLT_HOLE_M3 / 2)                     # flange inner M3 at 270 deg (Ø94)
    sk -= rrect(3.0, 22.0, -39.0, -15.0, r=3)                  # pass the thermal-bridge drop plates
    sk -= rrect(-22.0, -3.0, -39.0, -15.0, r=3)
    return sk

def hanger():
    return plate(hanger_profile(), 3.0)

def spreader():
    """6061 3 mm, 108 x 90. Screws at x -51.5/0/+51.5, y +-40.1; outer holes slotted 3.4 x 4.4 along X
    (HDPE-Al expansion over 103 mm span, 15-40 C: 0.46 mm > 0.4 clearance) [CALC]."""
    from build123d import SlotCenterToCenter, BuildSketch, Locations
    b = Box(108.0, 90.0, 3.0)
    b = fillet(b.edges().filter_by(Axis.Z), 4.0)
    for y in (-40.1, 40.1):
        b -= Pos(0, y, 0) * Cylinder(1.7, 5)
        for x in (-51.5, 51.5):
            with BuildSketch() as s:
                with Locations((x, y)):
                    SlotCenterToCenter(1.0, 3.4)
            b -= Pos(0, 0, -2.5) * extrude(s.sketch, 5)
    return b

def ring():
    """Split ring OD 88.4 (bore 88.5, expanded by M4 wedge screw), ID 74, length 10, 11 notches 9 wide."""
    r = Cylinder(44.2, 10.0) - Cylinder(37.0, 10.0)
    r -= Pos(0, 44.0, 0) * Box(2.0, 8.0, 12.0)                  # split at top (between O75/O105)
    for name in ("O15", "O45", "O75", "O105", "O135", "O165", "O195", "O225", "O270", "O315", "O345"):
        a = radians(float(name[1:]))
        rr = CAP_O270_R if name == "O270" else CAP_OUTER_R
        # ring local XY = (u, v) of cap view; notch radial slot centred on the hole
        r -= Pos(rr * cos(a), rr * sin(a), 0) * Rot(0, 0, float(name[1:])) * Box(11.0, 9.0, 12.0)
    return r + ring_lug(293.0) + ring_lug(247.0)

def ring_lug(ang=293.0):
    """Inward lug on a ring land (ring-local 293 / 247 deg, between cable notches), r 27-37.5, 14 wide, M3 tapped axially."""
    from math import radians as _r
    a = _r(ang)
    lug = Pos(32.25 * cos(a), 32.25 * sin(a), 0) * Rot(0, 0, ang) * Box(10.5, 14.0, 10.0)
    return lug - Pos(32.0 * cos(a), 32.0 * sin(a), 0) * Cylinder(1.25, 12.0)

def bridge(z_top_spreader, y_c=12.5, z_lug=8.5, t=5.0):
    """One-piece 6061 bent bridge, 5 mm: lap on spreader top, drop plate (14 wide) bolted to a ring lug face (2 per vehicle)."""
    lap = Pos(-101.325, y_c, z_top_spreader + t / 2) * Box(18.65, 20.0, t)
    drop_lo = z_lug - 7.0
    drop = Pos(-110.65 + t / 2, y_c, (drop_lo + z_top_spreader + t) / 2) * Box(t, 14.0, z_top_spreader + t - drop_lo)
    b = lap + drop
    return b - Pos(-110.65 + t / 2, y_c, z_lug) * Rot(0, 90, 0) * Cylinder(1.7, 8.0)
