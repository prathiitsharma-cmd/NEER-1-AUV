"""Modelled (non-STEP) electronics from published dimensions:
 - Jetson Orin Nano Dev Kit: NVIDIA envelope 100 x 79 x 21 (feet+carrier+module+thermal). Internal layout ESTIMATED.
 - Hitec HS-5055MG: 22.8 x 11.6 x 24.0 body, 32.2 over tabs (Hitec datasheet).
 - Amass XT90 pair: 21.0 x 10.9 housing x 30 (Amass XT90 drawing) - ESTIMATED where unpublished.
 - Copper bus bars 80 x 10 x 3."""
from build123d import Box, Cylinder, Pos, Rot, fillet, chamfer, Axis, Compound

def jetson():
    parts = {}
    pcb = Pos(0, 0, 3.0 + 0.8) * Box(100.0, 79.0, 1.6)
    feet = [Pos(x, y, 1.5) * Cylinder(2.5, 3.0) for x in (-46, 46) for y in (-35, 35)]
    module = Pos(-8.0, 0, 6.6) * Box(69.6, 45.0, 1.2)
    sink = Pos(-8.0, 0, 7.2 + 5.0) * Box(60.0, 45.0, 10.0)
    fins = sink
    for i in range(-5, 6):
        fins -= Pos(-8.0 + i * 5.0, 0, 14.5) * Box(2.2, 46.0, 6.0)
    fan = Pos(-8.0, 0, 17.2 + 2.0) * (Cylinder(18.0, 4.0) - Cylinder(5.0, 4.0))
    hub = Pos(-8.0, 0, 19.2) * Cylinder(5.0, 3.6)
    usb = [Pos(47.0, y, 4.6 + 3.5) * Box(14.0, 13.0, 7.0) for y in (-25.0, -8.0)]
    rj45 = Pos(44.0, 14.0, 4.6 + 6.5) * Box(20.0, 16.0, 13.0)
    dc = Pos(47.0, 31.0, 4.6 + 4.5) * Box(14.0, 9.0, 9.0)
    hdr = Pos(0.0, -36.0, 4.6 + 4.0) * Box(51.0, 5.0, 8.0)
    parts["pcb"] = pcb
    parts["feet"] = Compound(feet)
    parts["module"] = module
    parts["heatsink"] = fins
    parts["fan"] = fan + hub
    parts["conn"] = Compound(usb + [rj45, dc, hdr])
    return parts

def servo():
    body = Box(22.8, 11.6, 24.0)
    body = fillet(body.edges().filter_by(Axis.Z), 1.0)
    tabs = Pos(0, 0, 4.5) * Box(32.2, 11.6, 2.0)
    for x in (-14.2, 14.2):
        tabs -= Pos(x, 0, 4.5) * Cylinder(1.0, 4)
    spline = Pos(-5.7, 0, 12.0 + 2.0) * Cylinder(2.4, 4.0)
    return body + tabs + spline

def xt90():
    """Mated XT90 pair lying flat: 30 long (X) x 21 wide (Y) x 10.9 high (Z)."""
    h = Box(30.0, 21.0, 10.9)
    h = chamfer(h.edges().group_by(Axis.X)[-1], 1.0)
    for y in (-5.0, 5.0):
        h -= Pos(10.0, y, 0) * Rot(0, 90, 0) * Cylinder(2.8, 12.0)
    return h

def busbar():
    b = Box(80.0, 10.0, 3.0)
    b = fillet(b.edges().filter_by(Axis.Z), 2.0)
    for x in range(-35, 40, 10):
        b -= Pos(x, 0, 0) * Cylinder(1.7, 5)
    return b
