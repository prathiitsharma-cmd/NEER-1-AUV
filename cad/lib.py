"""Shared helpers: frames, vendor import, ISO fasteners, part registry."""
import os
from functools import lru_cache
from math import sqrt
from build123d import (Plane, Location, Vector, import_step, Solid, Shell, Compound, Part,
                       Cylinder, Box, extrude, chamfer, fillet, Axis, Align, Pos, Rot,
                       RegularPolygon, Circle, Sketch, Mode, Sphere, Cone, Torus, mirror)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VENDOR = os.path.join(ROOT, "vendor")

# ------------------------------------------------------------------ colours (spec §7)
COL = dict(
    HDPE="#2F69A6", FOAM="#E3A238", ACRYLIC="#CFE6EF", PC_CLEAR="#E2F2F8", ANOD="#3A3E45",
    POD_AL="#4C5A69", AL_BARE="#B3B8BE", SS="#C6C9CD", T200_BODY="#232528", T200_CAN="#34383D",
    RUBBER="#121212", PROP_CW="#2F7FD1", PROP_CCW="#F0B429", PCB="#1E6B3B", CHIP="#141517",
    COPPER="#C68A3E", BATT="#2B5CAD", BATT_LABEL="#E9E9E4", NYLON="#E9E9E4", KILL="#CD3B32",
    XT90="#E7C229", PEEK="#AB8B58", LIGHT_LENS="#FFF7E0", LENS="#1D2A38", CABLE="#1A1B1D",
    ESC_SHRINK="#7A2A24", FAN="#2A2A2A", WIRE_RED="#B3302A", WIRE_BLK="#161616", BRASS="#B5A642")
# finish table used by the renderer: (roughness, metalness, alpha, emissive)
FINISH = dict(
    HDPE=(0.82, 0.0, 1.0), FOAM=(0.95, 0.0, 1.0), ACRYLIC=(0.05, 0.0, 0.20), PC_CLEAR=(0.05, 0.0, 0.28),
    ANOD=(0.45, 0.45, 1.0), POD_AL=(0.45, 0.45, 1.0), AL_BARE=(0.35, 0.5, 1.0), SS=(0.3, 0.6, 1.0),
    T200_BODY=(0.5, 0.0, 1.0), RUBBER=(0.9, 0.0, 1.0), LENS=(0.1, 0.0, 1.0), LIGHT_LENS=(0.2, 0.0, 1.0))

# ------------------------------------------------------------------ frames
def unit(v):
    v = Vector(*v)
    return v / v.length

def frame(origin, x_to, z_to):
    """Location mapping local X->x_to, local Z->z_to, local origin->origin."""
    return Plane(origin=Vector(*origin), x_dir=unit(x_to), z_dir=unit(z_to)).location

def frame_at(local_pt, world_pt, x_to, z_to):
    """Location that maps local point local_pt onto world_pt with given axis mapping."""
    loc = frame((0, 0, 0), x_to, z_to)
    p = loc * Pos(*local_pt)
    off = Vector(*world_pt) - p.position
    return Location(off) * loc

# ------------------------------------------------------------------ vendor import
@lru_cache(maxsize=None)
def vendor_solids(fname):
    shp = import_step(os.path.join(VENDOR, fname))
    sols = list(shp.solids())
    if not sols:  # surface-only exports (e.g. WLP-M10-6.5) -> sew closed shells into solids
        sols = [Solid(sh) for sh in shp.shells()]
    return tuple(sols)

# ------------------------------------------------------------------ registry
class Item:
    __slots__ = ("name", "shape", "mat", "col", "group", "explode", "src", "qty_tag", "proxy")
    def __init__(self, name, shape, mat, col, group, explode=(0, 0, 0), src="own", qty_tag=None):
        self.name, self.shape, self.mat, self.col = name, shape, mat, col
        self.group, self.explode, self.src, self.qty_tag = group, explode, src, qty_tag
        self.proxy = None

class Registry(list):
    def add(self, name, shape, mat, col, group, explode=(0, 0, 0), src="own"):
        self.append(Item(name, shape, mat, col, group, explode, src))
        return shape

# ------------------------------------------------------------------ ISO fasteners
# ISO 4762 socket head cap screw: d -> (head dia dk, head height k, socket s, socket depth t)
ISO4762 = {2: (3.8, 2.0, 1.5, 1.0), 3: (5.5, 3.0, 2.5, 1.3), 4: (7.0, 4.0, 3.0, 2.0), 5: (8.5, 5.0, 4.0, 2.5),
           6: (10.0, 6.0, 5.0, 3.0), 8: (13.0, 8.0, 6.0, 4.0)}
ISO7089 = {3: (3.2, 7.0, 0.5), 4: (4.3, 9.0, 0.8), 5: (5.3, 10.0, 1.0), 6: (6.4, 12.0, 1.6), 8: (8.4, 16.0, 1.6)}
ISO10511 = {3: (5.5, 4.0), 4: (7.0, 5.0), 5: (8.0, 5.0), 6: (10.0, 6.0), 8: (13.0, 8.0)}  # s, m

def shcs(d, L):
    """ISO 4762 screw, head on +Z side of origin plane (underside of head at Z=0), shank to -L."""
    dk, k, s, t = ISO4762[d]
    head = Pos(0, 0, k / 2) * Cylinder(dk / 2, k)
    head = fillet(head.edges().group_by(Axis.Z)[-1], dk * 0.08)
    sock = Pos(0, 0, k - t / 2) * extrude(RegularPolygon(s / sqrt(3), 6), t, both=True)
    head = head - sock
    shank = Pos(0, 0, -L / 2) * Cylinder(d / 2, L)
    shank = chamfer(shank.edges().group_by(Axis.Z)[0], d * 0.12)
    return head + shank

def washer(d):
    di, do, h = ISO7089[d]
    return Pos(0, 0, h / 2) * (Cylinder(do / 2, h) - Cylinder(di / 2, h))

def nyloc(d):
    """ISO 10511 nyloc nut, bearing face at Z=0, extending +Z."""
    s, m = ISO10511[d]
    hexp = extrude(RegularPolygon(s / sqrt(3), 6), m * 0.72)
    hexp = chamfer(hexp.edges().group_by(Axis.Z)[0].filter_by(lambda e: True), s * 0.06)
    dome = Pos(0, 0, m * 0.72) * Cylinder(s * 0.46, m * 0.28, align=(Align.CENTER, Align.CENTER, Align.MIN))
    nut = hexp + dome
    return nut - Cylinder(d * 0.42, 3 * m)

def heatset(d, L):
    """Brass heat-set insert (knurl OD per CNC Kitchen/Ruthex M3 4.6, M4 5.6, M5 6.4, M6 8.0)."""
    od = {3: 4.6, 4: 5.6, 5: 6.4, 6: 8.0}[d]
    body = Pos(0, 0, -L / 2) * Cylinder(od / 2, L)
    return body - Pos(0, 0, -L / 2) * Cylinder(d * 0.42, L)

def bolt_stack(reg, name, d, L, at, axis_dir, grip, group, nut=True, explode=(0, 0, 0)):
    """Screw + washer under head, nyloc on far side after `grip` mm. axis_dir points from head into joint."""
    a = unit(axis_dir)
    if nut:  # auto length: grip + 2 washers + nyloc + 1.5 thread lead, rounded up to ISO 4762 preferred
        need = grip + 2 * ISO7089[d][2] + ISO10511[d][1] + 1.5
        L = next(l for l in (8, 10, 12, 16, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 80, 90, 100, 110, 120) if l >= need)
    loc = frame(at, (1, 0, 0) if abs(a.X) < 0.9 else (0, 1, 0), -a)  # local +Z = back toward head side
    w = washer(d)
    wh = ISO7089[d][2]
    reg.add(f"{name}_washer", loc * w, "SS316", COL["SS"], group, explode, f"ISO 7089 M{d}")
    reg.add(f"{name}_screw", loc * Pos(0, 0, wh) * shcs(d, L), "SS316", COL["SS"], group, explode, f"ISO 4762 M{d}x{L}")
    if nut:
        # far side: washer + nyloc
        far = frame(Vector(*at) + a * grip, (1, 0, 0) if abs(a.X) < 0.9 else (0, 1, 0), a)
        reg.add(f"{name}_washer2", far * w, "SS316", COL["SS"], group, explode, f"ISO 7089 M{d}")
        reg.add(f"{name}_nut", far * Pos(0, 0, wh) * nyloc(d), "SS316", COL["SS"], group, explode, f"ISO 10511 M{d}")
