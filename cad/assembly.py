"""NEER-1 assembly. build() -> Registry of Items (name, shape, material, colour, group, explode vector, source).
Build order (spec §8): skeleton -> frame -> enclosures -> thrusters -> sensors -> internals -> foam/ballast -> cables.
"""
import sys, os
from math import radians, cos, sin, sqrt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from params import *
from lib import *
from build123d import Pos, Rot, Cylinder, Torus, Box, Location, Vector, mirror, Plane, Compound
from parts import (side_plate, bulkhead, hull_strap, fishplate, vertical_web, corner_arm, angle6061, keel,
                   dvl_bracket, dcam_clamp, light_bracket, foam_block, foam_rod, ballast_plate, liner,
                   dcam_tube, tray, electronics, cable)

X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
nX, nY, nZ = (-1, 0, 0), (0, -1, 0), (0, 0, -1)

def V(*a):
    return Vector(*a)

# --------------------------------------------------------------------------- vendor placement
def vendor(reg, name, fname, loc, group, colour, mat="VENDOR", explode=(0, 0, 0), keep=None, src=None, proxy=None):
    """colour: str or callable(index, solid) -> str|None (None = drop solid)."""
    sols = vendor_solids(fname)
    out = []
    for i, s in enumerate(sols):
        if keep is not None and not keep(i, s):
            continue
        c = colour(i, s) if callable(colour) else colour
        if c is None:
            continue
        out.append((loc * s, c))
    # group same-colour solids so each named part keeps per-colour faces
    by = {}
    for sh, c in out:
        by.setdefault(c, []).append(sh)
    n0 = len(reg)
    for c, shs in by.items():
        key = [k for k, v in COL.items() if v == c]
        tag = key[0] if key else c
        shape = shs[0] if len(shs) == 1 else Compound(shs)
        reg.add(f"{name}" if len(by) == 1 else f"{name}__{tag}", shape, mat, c, group, explode,
                src or f"COTS {fname.split('__')[1]}")
    if proxy:   # valid stand-in solid for boolean checks (vendor surface model is not a valid OCC solid)
        reg[n0].proxy = Compound([loc * s for s in vendor_solids(proxy)])

def oring(major, minor):
    return Torus(major, minor)

def build(with_cables=True):
    R = Registry()

    # =================================================================== FRAME
    for sy, nm in ((1, "P"), (-1, "S")):
        sp = side_plate.make()
        loc = frame((0, sy * SIDE_Y_OUT if sy > 0 else -SIDE_Y_IN, 0), X, nY)   # local Z -> -Y
        R.add(f"SIDE_PLATE_{nm}", loc * sp, "HDPE", COL["HDPE"], "FRAME", (0, sy * 160, 0))
    for (x0, x1), nm in zip(BULK_X, ("FWD", "AFT")):
        b = bulkhead.make(front=(nm == "FWD"))
        R.add(f"BULKHEAD_{nm}", frame((x0, 0, 0), Y, X) * b, "HDPE", COL["HDPE"], "FRAME", (0, 0, 0))
        s = hull_strap.make()
        R.add(f"HULL_STRAP_{nm}", frame((x0, 0, 0), Y, X) * s, "HDPE", COL["HDPE"], "FRAME", (0, 0, 120))
        # fishplates on the outboard face (fwd: X 95-98, aft: X -98..-95)
        xo = x1 if nm == "FWD" else x0 - 3.0
        for sy in (1, -1):
            fp = fishplate.make()
            if sy < 0:
                fp = mirror(fp, Plane.YZ)
            R.add(f"FISHPLATE_{nm}_{'P' if sy > 0 else 'S'}", frame((xo, 0, 0), Y, X) * fp, "AL6061", COL["AL_BARE"], "FRAME", (0, 0, 120))
            for z in (84.5, 101.0):
                d = 1 if nm == "FWD" else -1
                bolt_stack(R, f"FISH_{nm}_{sy}_{z}", 4, 20, (xo + (3.0 if nm == "FWD" else 0.0), sy * 75.0, z),
                           (-d, 0, 0), 13.0, "FASTENERS", explode=(0, 0, 120))
        # liners: hull saddle ring + pod rings
        R.add(f"LINER_HULL_{nm}", frame((x0, 0, HULL_Z), Y, X) * liner.ring(TUBE4_OD / 2, BULK_SADDLE_R, 10.0).moved(Pos(0, 0, 5)),
              "EPDM", COL["RUBBER"], "FRAME")
        for sy in (1, -1):
            R.add(f"LINER_POD_{nm}_{sy}", frame((x0, sy * POD_Y, POD_Z), Y, X) * liner.ring(TUBE3_OD / 2, BULK_BATT_R, 10.0).moved(Pos(0, 0, 5)),
                  "EPDM", COL["RUBBER"], "FRAME")

    # bulkhead <-> side-plate angles: legs on bulkhead outer face and side-plate inner face
    for (x0, x1), nm in zip(BULK_X, ("FWD", "AFT")):
        d = 1 if nm == "FWD" else -1
        xf = x1 if nm == "FWD" else x0          # bulkhead outer face
        for sy in (1, -1):
            for z in ANGLE_Z:
                L = 20.0
                a = angle6061.make(L, holes_a=[(15.0, L / 2)], holes_b=[(11.5, L / 2)])
                # local leg A along +X -> world d*X (side-plate leg), leg B along +Y -> world -sy*Y (bulkhead leg)
                x_to = (d, 0, 0); y_to = (0, -sy, 0)
                z_to = tuple(Vector(*x_to).cross(Vector(*y_to)))
                loc = frame((xf, sy * SIDE_Y_IN, z - L / 2 * z_to[2]), x_to, z_to)
                R.add(f"ANGLE_BH_{nm}_{sy}_{z}", loc * a, "AL6061", COL["AL_BARE"], "FRAME")
                bolt_stack(R, f"BH_SP_{nm}_{sy}_{z}", 5, 25, (xf + d * 15.0, sy * SIDE_Y_OUT, z), (0, -sy, 0), 13.0, "FASTENERS",
                           explode=(0, sy * 160, 0))
                bolt_stack(R, f"BH_BK_{nm}_{sy}_{z}", 5, 25, (xf + d * 3.0, sy * 108.5, z), (-d, 0, 0), 13.0, "FASTENERS")

    # keel + 2 angles (both faces) at the front bulkhead
    R.add("KEEL", frame((0, KEEL["t"] / 2, 0), X, nY) * keel.make(), "HDPE", COL["HDPE"], "FRAME", (0, 0, -60))
    for sy in (1, -1):
        L = 30.0
        a = angle6061.make(L, holes_a=[(16.0, 8.0), (16.0, 22.0)], holes_b=[(14.0, 8.0), (14.0, 22.0)])
        # leg A along +X (keel face), leg B along sy*Y (bulkhead face)
        x_to = (1, 0, 0); y_to = (0, sy, 0)
        z_to = tuple(Vector(*x_to).cross(Vector(*y_to)))
        R.add(f"ANGLE_KEEL_{sy}", frame((95.0, sy * 5.0, -60.0 if z_to[2] > 0 else -30.0), x_to, z_to) * a,
              "AL6061", COL["AL_BARE"], "FRAME", (0, 0, -60))
        for z in (-52.0, -38.0):
            bolt_stack(R, f"KEEL_BH_{sy}_{z}", 5, 25, (98.0, sy * 19.0, z), (-1, 0, 0), 13.0, "FASTENERS", explode=(0, 0, -60))
    for z in (-52.0, -38.0):
        bolt_stack(R, f"KEEL_X_{z}", 5, 25, (111.0, 8.0, z), (0, -1, 0), 16.0, "FASTENERS", explode=(0, 0, -60))

    # vertical-thruster webs (Y 130->146) + 2x M5 from inside into heat-set inserts
    for nm in ("VFL", "VFR", "VRL", "VRR"):
        cx, cy, cz = THRUSTERS[nm]["c"]
        sy = 1 if cy > 0 else -1
        w = vertical_web.make()
        loc = frame((cx, sy * (SIDE_Y_OUT + VWEB_T) if sy > 0 else -SIDE_Y_OUT, 0), X, nY)
        R.add(f"WEB_{nm}", loc * w, "HDPE", COL["HDPE"], "FRAME", (0, sy * 160, 0))
        for z in (37.0, 110.0):
            R.add(f"INSERT_{nm}_{z}", frame((cx, sy * SIDE_Y_OUT, z), X, (0, -sy, 0)) * heatset(5, 10.0),
                  "BRASS", COL["BRASS"], "FASTENERS", (0, sy * 160, 0), "heat-set insert M5x10")
            bolt_stack(R, f"WEB_{nm}_{z}", 5, 20, (cx, sy * SIDE_Y_IN, z), (0, sy, 0), 10.0, "FASTENERS", nut=False,
                       explode=(0, sy * 160, 0))

    # corner arms (Z 25-35) + 2 angles each
    for nm in ("FL", "FR", "RL", "RR"):
        cx, cy, cz = THRUSTERS[nm]["c"]
        sx, sy = (1 if cx > 0 else -1), (1 if cy > 0 else -1)
        R.add(f"ARM_{nm}", Pos(0, 0, ARM_Z[0]) * corner_arm.make(nm), "HDPE", COL["HDPE"], "FRAME",
              (sx * 40, sy * 160, 30))
        for x in (135.5, 162.5):
            L = 15.0
            a = angle6061.make(L, holes_a=[(13.0, L / 2)], holes_b=[(13.0, L / 2)])
            # leg A along +sy*Y on top of arm (Z 35), leg B up the side-plate outer face
            x_to = (0, sy, 0); y_to = (0, 0, 1)
            z_to = tuple(Vector(*x_to).cross(Vector(*y_to)))
            R.add(f"ANGLE_ARM_{nm}_{x}", frame((sx * x - L / 2 * z_to[0], sy * SIDE_Y_OUT, ARM_Z[1]), x_to, z_to) * a,
                  "AL6061", COL["AL_BARE"], "FRAME", (sx * 40, sy * 160, 30))
            bolt_stack(R, f"ARM_SP_{nm}_{x}", 5, 25, (sx * x, sy * (SIDE_Y_OUT + 3.0), 48.0), (0, -sy, 0), 13.0, "FASTENERS",
                       explode=(sx * 40, sy * 160, 30))
            R.add(f"INSERT_ARM_{nm}_{x}", frame((sx * x, sy * 143.0, ARM_Z[1]), X, Z) * heatset(5, 8.0), "BRASS", COL["BRASS"],
                  "FASTENERS", (sx * 40, sy * 160, 30), "heat-set insert M5x8")
            bolt_stack(R, f"ARM_TOP_{nm}_{x}", 5, 12, (sx * x, sy * 143.0, ARM_Z[1] + 3.0), (0, 0, -1), 3.0, "FASTENERS", nut=False,
                       explode=(sx * 40, sy * 160, 30))

    # DVL bracket (Z -118..-108) + angle to keel
    R.add("DVL_BRACKET", Pos(0, 0, -118.0) * dvl_bracket.make(), "HDPE", COL["HDPE"], "SENSORS", (0, 0, -90))
    L = 45.0
    a = angle6061.make(L, holes_a=[(13.0, 10.0), (13.0, 35.0)], holes_b=[(20.0, 10.0), (20.0, 35.0)])
    R.add("ANGLE_DVL", frame((DVL_X - L / 2, 5.0, -108.0), (0, 1, 0), (1, 0, 0)) * a, "AL6061", COL["AL_BARE"], "SENSORS", (0, 0, -90))
    for x in (DVL_X - 12.5, DVL_X + 12.5):
        R.add(f"INSERT_DVLB_{x}", frame((x, 18.0, -108.0), X, Z) * heatset(5, 8.0), "BRASS", COL["BRASS"], "FASTENERS", (0, 0, -90), "heat-set insert M5x8")
        bolt_stack(R, f"DVLB_TOP_{x}", 5, 12, (x, 18.0, -105.0), (0, 0, -1), 3.0, "FASTENERS", nut=False, explode=(0, 0, -90))
        R.add(f"INSERT_KEEL_{x}", frame((x, 5.0, -88.0), X, (0, 1, 0)) * heatset(5, 8.0), "BRASS", COL["BRASS"], "FASTENERS", (0, 0, -90), "heat-set insert M5x8")
        bolt_stack(R, f"DVLB_KEEL_{x}", 5, 10, (x, 8.0, -88.0), (0, -1, 0), 3.0, "FASTENERS", nut=False, explode=(0, 0, -90))

    # down-cam clamp
    for half in ("block", "cap"):
        R.add(f"DCAM_CLAMP_{half.upper()}", Pos(0, 0, -116.0) * dcam_clamp.make(half), "HDPE", COL["HDPE"], "SENSORS",
              (0, -60 if half == "cap" else 0, -90))
    R.add("LINER_DCAM", Pos(DCAM_X, DCAM_Y, -106.0) * liner.ring(TUBE2_OD / 2, 30.5, 20.0), "EPDM", COL["RUBBER"], "SENSORS", (0, 0, -90))
    for x in (DCAM_X - 33.5, DCAM_X + 33.5):
        bolt_stack(R, f"DCAM_CLAMP_{x}", 5, 90, (x, 5.0, -106.0), (0, -1, 0), 80.0, "FASTENERS", explode=(0, 0, -90))

    # light brackets (front, both sides)
    for sy, nm in ((1, "P"), (-1, "S")):
        for half in ("lower", "cap"):
            p = light_bracket.make(half, nm)
            # profile (u=|Y|, v=Z), thickness along +X from 180
            loc = frame((180.0, 0, 0), (0, sy, 0), (0, 0, 0)) if False else None
            x_to = (0, sy, 0); y_to = (0, 0, 1)
            z_to = tuple(Vector(*x_to).cross(Vector(*y_to)))
            base = 184.0 if z_to[0] > 0 else 210.0
            shp = frame((base, 0, 0), x_to, z_to) * p
            R.add(f"LIGHT_BRKT_{nm}_{half.upper()}", shp, "HDPE", COL["HDPE"], "SENSORS", (40, sy * 120, 0))
        for xi in (190.0, 204.0):
            R.add(f"INSERT_LB_{nm}_{xi}", frame((xi, sy * SIDE_Y_OUT, 48.0), X, (0, -sy, 0)) * heatset(4, 8.0),
                  "BRASS", COL["BRASS"], "FASTENERS", (40, sy * 120, 0), "heat-set insert M4x8")
            bolt_stack(R, f"LB_{nm}_{xi}", 4, 16, (xi, sy * SIDE_Y_IN, 48.0), (0, sy, 0), 10.0, "FASTENERS", nut=False,
                       explode=(40, sy * 120, 0))
        for yy in (139.5, 186.5):
            R.add(f"INSERT_LBC_{nm}_{yy}", frame((197.0, sy * yy, LIGHT_Z), X, Z) * heatset(4, 6.0), "BRASS", COL["BRASS"],
                  "FASTENERS", (40, sy * 120, 0), "heat-set insert M4x6")
            bolt_stack(R, f"LBC_{nm}_{yy}", 4, 30, (197.0, sy * yy, 88.0), (0, 0, -1), 24.0, "FASTENERS", nut=False, explode=(40, sy * 120, 0))

    # =================================================================== MAIN HULL (4")
    hull_ex = (0, 0, 0)
    vendor(R, "HULL_TUBE", "WTE4_TUBE_ACRYLIC_300__BR-101052-300_RevB.STEP", Pos(HULL_X_FRONT, 0, HULL_Z), "HULL",
           COL["ACRYLIC"], src="COTS Blue Robotics BR-101052-300")
    Lf = frame((X_PISTON_FRONT, 0, HULL_Z), Y, X)
    Lr = frame((X_PISTON_REAR, 0, HULL_Z), nY, nX)
    vendor(R, "FLANGE4_FWD", "WTE4_FLANGE__BR-101040_RevC.step", Lf, "HULL", COL["ANOD"], src="COTS Blue Robotics BR-100665")
    vendor(R, "FLANGE4_AFT", "WTE4_FLANGE__BR-101040_RevC.step", Lr, "HULL", COL["ANOD"], explode=(-300, 0, 0), src="COTS Blue Robotics BR-100665")
    for L_, nm, ex in ((Lf, "FWD", (0, 0, 0)), (Lr, "AFT", (-300, 0, 0))):
        for zc in (4.25, 10.25):
            R.add(f"ORING4_{nm}_{zc}", L_ * Pos(0, 0, zc) * oring(51.09, 1.03), "EPDM", COL["RUBBER"], "HULL", ex, "AS568-153 (per WTE gland)")
        R.add(f"ORING4_{nm}_FACE", L_ * Pos(0, 0, 26.05) * oring(49.11, 0.94), "EPDM", COL["RUBBER"], "HULL", ex, "AS568-154 face")
    dome_loc = frame((X_FRONT_FACE, 0, HULL_Z), (0, -cos(radians(30)), sin(radians(30))), (0, sin(radians(30)), cos(radians(30))))
    # dome local Y = axis -> world +X: x_to, z_to perpendicular to X, rotated 30 deg so ring screws meet the flange taps
    vendor(R, "DOME4", "WTE4_DOME_PC__WTE4-P-DOME-R4.STEP", dome_loc, "HULL", COL["PC_CLEAR"], explode=(140, 0, 0),
           src="COTS Blue Robotics BR-100495")
    vendor(R, "DOME4_RING", "WTE4_DOME_RING_PC__WTE4-P-DOME-RETAINING-RING-R1.STEP", dome_loc, "HULL", COL["T200_BODY"],
           explode=(140, 0, 0), src="COTS Blue Robotics BR-100495")
    cap_loc = frame((X_REAR_FACE, 0, HULL_Z), nY, nX)
    vendor(R, "ENDCAP4_18H", "WTE4_ENDCAP_18H__WTE4-M-END-CAP-18-HOLE-R2.STEP", cap_loc, "HULL", COL["ANOD"],
           explode=(-300, 0, 0), src="COTS Blue Robotics BR-102993-003")
    # flange/cap and dome-ring screws M3x12 on Ø108 at 30+60k
    for k in range(6):
        a = radians(30 + 60 * k)
        u, v = 54.0 * cos(a), 54.0 * sin(a)
        R.add(f"CAP4_SCREW_{k}", frame((X_CAP_OUT, -u, HULL_Z + v), (0, 1, 0), nX) * shcs(3, 12), "SS316", COL["SS"], "FASTENERS",
              (-300, 0, 0), "ISO 4762 M3x12")
        R.add(f"DOME4_SCREW_{k}", frame((X_FRONT_FACE + 6.69, u, HULL_Z + v), (0, 1, 0), X) * shcs(3, 12), "SS316", COL["SS"], "FASTENERS",
              (140, 0, 0), "ISO 4762 M3x12")

    # penetrators on the rear cap per PEN_MAP
    pen_tip = {}
    for hole, dev in PEN_MAP.items():
        y, z = cap_hole_yz(hole)
        seat = (X_CAP_OUT, y, z)
        if dev in ("FL", "FR", "RL", "RR", "VFL", "VFR", "VRL", "VRR"):
            fn, L_tot = "WLP_M10_6P5__WLP-M10-6.5MM-R1-PUBLIC.STEP", 44.0
        elif dev.startswith("BATT"):
            fn, L_tot = "WLP_M10_8P5__WLP-M10-8.5MM-PUBLIC.step", 46.0
        elif dev in ("LIGHT_P", "LIGHT_S", "DVL", "DOWNCAM"):
            fn, L_tot = "WLP_M10_4P5__WLP-M10-4.5MM-PUBLIC.step", 38.0
        elif dev == "SPARE":
            fn, L_tot = "WL_M10_BLANK__WL-M10-BLANK-PUBLIC.STEP", 28.0
        else:
            fn, L_tot = None, 0
        if fn:
            loc = frame_at((0, 20.05, 0), seat, (0, 0, 1), (0, 1, 0)) if False else None
            # local Y -> -X (outward); local Z -> +Z
            base = frame((0, 0, 0), (0, 1, 0), (0, 0, 1))  # placeholder (not used)
            L_ = Location(V(seat) - V(-20.05 * -1.0, 0, 0)) if False else None
            rot = frame((0, 0, 0), (0, -1, 0), (0, 0, 1))   # local X->-Y, local Z->Z, so local Y -> Z x X = (1,0,0)?
            # need local Y -> -X: choose x_to = +Y, z_to = +Z gives y_to = Z x Y = -X
            rot = frame((0, 0, 0), (0, 1, 0), (0, 0, 1))
            loc = Location(V(*seat) - (rot * Pos(0, 20.05, 0)).position) * rot
            vendor(R, f"PEN_{hole}_{dev}", fn, loc, "HULL", COL["ANOD"], explode=(-300, 0, 0), src=f"COTS Blue Robotics {fn.split('__')[1][:-5]}",
                   proxy="WLP_M10_8P5__WLP-M10-8.5MM-PUBLIC.step" if "6P5" in fn else None)
            pen_tip[dev] = (X_CAP_OUT - (L_tot - 20.05), y, z)
        elif dev in ("KILL", "VENT"):
            fn = "SWITCH_M10__SWITCH-M10-5A-R1-RP.STEP" if dev == "KILL" else "VENT_M10__VENT-M10-R1-RP.STEP"
            rot = frame((0, 0, 0), (0, -1, 0), (0, 0, 1))    # y_to = Z x (-Y) = +X ; local -Y -> -X outward
            loc = Location(V(*seat) - (rot * Pos(0, -20.05, 0)).position) * rot
            col = (lambda i, s: COL["KILL"] if s.bounding_box().min.Y < -38 and dev == "KILL" else COL["ANOD"])
            vendor(R, f"{dev}_{hole}", fn, loc, "HULL", col, explode=(-300, 0, 0))
            if dev == "VENT":
                vendor(R, "VENT_PLUG_HULL", "VENT_M10_PLUG__VENT-M10-PLUG-R1-RP.STEP",
                       frame((X_CAP_OUT - 44.4, seat[1], seat[2]), (0, 1, 0), (-1, 0, 0)), "HULL", COL["KILL"], explode=(-300, 0, 0))
        elif dev == "BAR30":
            rot = frame((0, 0, 0), (0, 1, 0), (0, 0, 1))     # local Y -> -X
            loc = Location(V(*seat) - (rot * Pos(0, 0.05, 0)).position) * rot
            vendor(R, "BAR30", "BAR30__BAR30-ASM-R2-PUBLIC.STEP", loc, "HULL", COL["SS"], explode=(-300, 0, 0),
                   keep=lambda i, s: s.bounding_box().min.Y > -25.0)
        if hole[0] in "IC":   # through holes: WetLink nut inside, on the spigot face
            R.add(f"WLNUT_{hole}", frame((X_REAR_FACE + CAP4_SPIGOT + 4.0, y, z), (1, 0, 0), (0, 0, 1)) *
                  vendor_solids("WL_M10_NUT__WL-M10-NUT-PUBLIC.STEP")[0], "AL6061", COL["ANOD"], "HULL", (-300, 0, 0),
                  "COTS Blue Robotics WL-M10-NUT")

    # =================================================================== BATTERY PODS (3")
    for sy, nm in ((1, "P"), (-1, "S")):
        y = sy * POD_Y
        ex = (-380, 0, 0)
        vendor(R, f"POD_{nm}_TUBE", "WTE3_TUBE_AL_240__BR-106278-240_RevB.STEP", Pos(POD_X_HALF, y, POD_Z), "PODS",
               COL["POD_AL"], explode=ex, src="COTS Blue Robotics BR-106278-240")
        for fwd in (True, False):
            xp = POD_X_HALF - FL3_SHOULDER if fwd else -POD_X_HALF + FL3_SHOULDER
            Lfl = frame((xp, y, POD_Z), Y, X) if fwd else frame((xp, y, POD_Z), nY, nX)
            tag = "FWD" if fwd else "AFT"
            vendor(R, f"POD_{nm}_FLANGE_{tag}", "WTE3_FLANGE__BR-100416_RevC.step", Lfl, "PODS", COL["ANOD"], explode=ex,
                   src="COTS Blue Robotics BR-100647")
            for zc in (4.75, 11.25):
                R.add(f"ORING3_{nm}_{tag}_{zc}", Lfl * Pos(0, 0, zc) * oring(39.09, 1.03), "EPDM", COL["RUBBER"], "PODS", ex, "AS568 per WTE3 gland")
            R.add(f"ORING3_{nm}_{tag}_FACE", Lfl * Pos(0, 0, 26.05) * oring(36.41, 0.94), "EPDM", COL["RUBBER"], "PODS", ex, "AS568 face")
            xc = POD_X_HALF + FL3_PROUD if fwd else -POD_X_HALF - FL3_PROUD
            Lc = frame((xc, y, POD_Z), Y, X) if fwd else frame((xc, y, POD_Z), nY, nX)
            fn = "WTE3_ENDCAP_BLANK__WTE3-M-END-CAP-R1.STEP" if fwd else "WTE3_ENDCAP_4H__WTE3-M-END-CAP-4-HOLE-R1.STEP"
            vendor(R, f"POD_{nm}_CAP_{tag}", fn, Lc, "PODS", COL["ANOD"], explode=ex, src="COTS Blue Robotics BR-100949")
            xo = xc + (CAP3_T if fwd else -CAP3_T)
            for k in range(6):
                a = radians(30 + 60 * k)
                u, v = 41.3 * cos(a), 41.3 * sin(a)
                R.add(f"POD_{nm}_{tag}_SCREW_{k}", frame((xo, y + (u if fwd else -u), POD_Z + v), (0, 1, 0), X if fwd else nX) * shcs(3, 12),
                      "SS316", COL["SS"], "FASTENERS", ex, "ISO 4762 M3x12")
            if not fwd:
                # 4 holes r18 @45: local u -> -Y (aft frame), power inboard-upper, vent inboard-lower, blanks outboard
                for ang in (45, 135, 225, 315):
                    u, v = 18.0 * cos(radians(ang)), 18.0 * sin(radians(ang))
                    yy, zz = y - u, POD_Z + v
                    inboard = (-u) * (-sy) > 0
                    seat = (xo, yy, zz)
                    if inboard and v > 0:
                        fn2, Lt = "WLP_M10_8P5__WLP-M10-8.5MM-PUBLIC.step", 46.0; dev = "POWER"
                        pen_tip[f"PODPWR_{nm}"] = (xo - (Lt - 20.05), yy, zz)
                    elif inboard:
                        fn2 = None; dev = "VENT"
                    else:
                        fn2, Lt = "WL_M10_BLANK__WL-M10-BLANK-PUBLIC.STEP", 28.0; dev = "BLANK"
                    if fn2:
                        rot = frame((0, 0, 0), (0, 1, 0), (0, 0, 1))
                        vendor(R, f"POD_{nm}_{dev}_{ang}", fn2, Location(V(*seat) - (rot * Pos(0, 20.05, 0)).position) * rot, "PODS",
                               COL["ANOD"], explode=ex)
                    else:
                        rot = frame((0, 0, 0), (0, -1, 0), (0, 0, 1))
                        vendor(R, f"POD_{nm}_VENT", "VENT_M10__VENT-M10-R1-RP.STEP",
                               Location(V(*seat) - (rot * Pos(0, -20.05, 0)).position) * rot, "PODS", COL["ANOD"], explode=ex)
                    R.add(f"POD_{nm}_NUT_{ang}", frame((xc + 4.0, yy, zz), (1, 0, 0), (0, 0, 1)) *
                          vendor_solids("WL_M10_NUT__WL-M10-NUT-PUBLIC.STEP")[0], "AL6061", COL["ANOD"], "PODS", ex, "COTS WL-M10-NUT")
        vendor(R, f"BATTERY_{nm}", "BATTERY_4S_18AH__BATTERY-LI-4S-18AH-R1.STEP", frame((-BATT_L / 2, y, POD_Z), Y, X), "PODS",
               COL["BATT"], explode=ex, src="COTS Blue Robotics BR-104219 (4S 18Ah)")

    # =================================================================== THRUSTERS
    t200_col = {0: "T200_BODY", 3: "T200_CAN", 5: "T200_BODY", 11: "T200_BODY", 13: "PROP"}
    for nm, d in THRUSTERS.items():
        c = d["c"]; n = d["n"]
        x_to = tuple(-v for v in n)
        pd = pad_dir(nm)
        z_to = tuple(-v for v in pd)
        loc = frame_at((T200_BB_CX, 0, 0), c, x_to, z_to)
        prop = COL["PROP_CW"] if d["hand"] == "CW" else COL["PROP_CCW"]
        def colf(i, s, prop=prop):
            k = t200_col.get(i)
            if k == "PROP":
                return prop
            if k:
                return COL[k]
            if i in (6, 7, 8, 9, 10):
                return COL["BRASS"]
            return COL["SS"]
        sx = 1 if c[0] > 0 else -1
        sy = 1 if c[1] > 0 else -1
        ex = (0, sy * 230, 0) if nm.startswith("V") else (sx * 40, sy * 160, -70)
        if d["hand"] == "CCW":
            # CCW: mirror the vendor (CW, BR-100228-001) propeller about the local XZ plane
            sols = vendor_solids("T200__T200.STEP")
            for i, s in enumerate(sols):
                sh = mirror(s, Plane.XZ) if i == 13 else s
                cc = colf(i, s)
                R.add(f"T200_{nm}_s{i}", loc * sh, "VENDOR", cc, "THRUSTERS", ex, "COTS Blue Robotics T200 BR-100228-002 (CCW prop mirrored)")
        else:
            vendor(R, f"T200_{nm}", "T200__T200.STEP", loc, "THRUSTERS", colf, explode=ex, src="COTS Blue Robotics T200 BR-100228-001")
        # pad screws: 4x M3x20 + M6x20 through mount plate into T200 inserts
        mount_t = VWEB_T if nm.startswith("V") else (ARM_Z[1] - ARM_Z[0])
        for (lx, ly), dd in [((T200_M6_X, 0.0), 6)] + [(p, 3) for p in T200_M3]:
            pw = (loc * Pos(lx, ly, -T200_PAD)).position          # point on pad plane
            pdv = V(*pd)
            head = pw + pdv * mount_t
            L = 20 if dd == 6 else 16
            R.add(f"PAD_{nm}_{lx}_{ly}", frame(tuple(head), (1, 0, 0) if abs(pdv.X) < 0.9 else (0, 1, 0), tuple(pdv)) * shcs(dd, L),
                  "SS316", COL["SS"], "FASTENERS", ex, f"ISO 4762 M{dd}x{L}")

    # =================================================================== SENSORS
    # lights (rib outboard), emit +X
    for sy, nm in ((1, "P"), (-1, "S")):
        x_to = (0, -sy, 0)
        loc = frame_at((19.98, 390.53, -52.89), (LIGHT_X_FRONT, sy * LIGHT_Y, LIGHT_Z), x_to, (-1, 0, 0))
        def lcol(i, s):
            if i == 2:
                return COL["LIGHT_LENS"]
            if i == 3:
                return COL["PCB"]
            if i in (11, 12, 13, 14, 15, 16, 9, 10, 17, 18):
                return COL["SS"]
            return COL["ANOD"]
        vendor(R, f"LUMEN_{nm}", "LUMEN__LUMEN-ASM-R3-PUBLIC.STEP", loc, "SENSORS", lcol, explode=(40, sy * 120, 0),
               src="COTS Blue Robotics Lumen R3")
        pen_tip[f"LIGHT_{nm}_SRC"] = tuple((loc * Pos(19.98, 383.03, 25.5)).position)

    # DVL A50: transducers down, cable stub to +Y
    dvl_loc = frame((DVL_X, DVL_Y, -118.0), (-S2, S2, 0), (-S2, -S2, 0))
    def dcol(i, s):
        if i == 0: return COL["PEEK"]
        if i in (1, 2, 3, 4): return COL["LENS"]
        return COL["CABLE"]
    vendor(R, "DVL_A50", "DVL_A50__WL-11007-1_DVL.step", dvl_loc, "SENSORS", dcol, explode=(0, 0, -90),
           src="COTS Water Linked DVL A50 (via Blue Robotics BR-101756)")
    for (u, v) in dvl_bracket.dvl_holes():
        R.add(f"DVL_SCREW_{u}_{v}", Pos(u, v, -118.0 + 7.0) * shcs(3, 10), "SS316", COL["SS"], "FASTENERS", (0, 0, -90), "ISO 4762 M3x10")
    pen_tip["DVL_SRC"] = tuple((dvl_loc * Pos(84.0, 10.8, -84.0)).position)

    # down-camera pod
    ex = (0, 0, -90)
    R.add("DCAM_TUBE", frame((DCAM_X, DCAM_Y, -69.0), (0, 0, 1), (1, 0, 0)) * dcam_tube.make(), "ACRYLIC", COL["ACRYLIC"], "SENSORS", ex,
          "Custom: BR-100230-101 cut to 60 + re-machined end (D2)")
    Lb = frame((DCAM_X, DCAM_Y, -136.65 + FL2_OVERALL), X, nZ)
    vendor(R, "DCAM_FLANGE", "WTE2_FLANGE__BR-102922-998_RevB.step", Lb, "SENSORS", COL["ANOD"], explode=ex, src="COTS Blue Robotics BR-100276-998")
    vendor(R, "DCAM_WINDOW", "WTE2_ENDCAP_ACRYLIC__WTE2-P-END-CAP-R2.STEP", frame((DCAM_X, DCAM_Y, -136.65), X, nZ), "SENSORS",
           COL["PC_CLEAR"], explode=ex, src="COTS Blue Robotics BR-100094")
    Lt = frame((DCAM_X, DCAM_Y, -82.85), X, Z)
    vendor(R, "DCAM_CAP", "WTE2_FLANGECAP_2H__BR-102922-002_RevB.step", Lt, "SENSORS", COL["ANOD"], explode=ex, src="COTS Blue Robotics BR-100276-002")
    for L_, nm in ((Lb, "B"), (Lt, "T")):
        for zc in (2.9, 6.9):
            R.add(f"ORING2_{nm}_{zc}", L_ * Pos(0, 0, zc) * oring(24.96, 0.66), "EPDM", COL["RUBBER"], "SENSORS", ex, "AS568 per WTE2 gland")
    R.add("ORING2_B_FACE", Lb * Pos(0, 0, 20.84) * oring(21.6, 0.66), "EPDM", COL["RUBBER"], "SENSORS", ex, "AS568 face")
    for k in range(6):
        a = radians(30 + 60 * k)
        R.add(f"DCAM_WIN_SCREW_{k}", frame((DCAM_X + 25.4 * cos(a), DCAM_Y + 25.4 * sin(a), DCAM_WINDOW_Z), X, nZ) * shcs(2, 8),
              "SS316", COL["SS"], "FASTENERS", ex, "ISO 4762 M2x8")
    top = -82.85 + FL2_OVERALL
    rot = frame((0, 0, 0), (1, 0, 0), (0, 1, 0))   # local Y -> ? need local Y -> +Z: x_to=X, z_to=-Y gives y_to = Z
    rot = frame((0, 0, 0), (1, 0, 0), (0, -1, 0))
    seat = (DCAM_X, DCAM_Y + 10.0, top)
    vendor(R, "DCAM_PEN", "WLP_M10_4P5__WLP-M10-4.5MM-PUBLIC.step", Location(V(*seat) - (rot * Pos(0, 20.05, 0)).position) * rot,
           "SENSORS", COL["ANOD"], explode=ex)
    pen_tip["DOWNCAM_SRC"] = (DCAM_X, DCAM_Y + 10.0, top + 38.0 - 20.05)
    rot2 = frame((0, 0, 0), (1, 0, 0), (0, 1, 0))   # local -Y -> +Z
    seat2 = (DCAM_X, DCAM_Y - 10.0, top)
    vendor(R, "DCAM_VENT", "VENT_M10__VENT-M10-R1-RP.STEP", Location(V(*seat2) - (rot2 * Pos(0, -20.05, 0)).position) * rot2,
           "SENSORS", COL["ANOD"], explode=ex)
    for yy in (DCAM_Y + 10.0, DCAM_Y - 10.0):
        R.add(f"DCAM_NUT_{yy}", frame((DCAM_X, yy, -82.85 + 15.7 - 4.0), (0, 0, 1), (1, 0, 0)) *
              vendor_solids("WL_M10_NUT__WL-M10-NUT-PUBLIC.STEP")[0], "AL6061", COL["ANOD"], "SENSORS", ex, "COTS WL-M10-NUT")
    # down camera (lens -Z) on a holder disc in the bottom flange bore
    cam_loc = frame_at((16.0, 23.35, -16.0), (DCAM_X, DCAM_Y, -134.0), X, (0, 1, 0))
    def ccol(i, s): return COL["PCB"] if i == 0 else COL["LENS"]
    vendor(R, "DCAM_CAMERA", "CAMERA_LOWLIGHT__LOW-LIGHT-HD-USB-CAMERA-R1.STEP", cam_loc, "SENSORS", ccol, explode=ex)
    holder = Cylinder(22.5, 4.0) - Box(26.0, 26.0, 6.0)
    R.add("DCAM_HOLDER", Pos(DCAM_X, DCAM_Y, -134.0 + 23.35 + 6.0 + 2.0) * holder, "HDPE", COL["HDPE"], "SENSORS", ex)

    # =================================================================== ELECTRONICS (hull internals)
    ex = (-300, 0, 0)
    ztop = TRAY_Z_TOP
    R.add("TRAY", Pos(0, 0, ztop - TRAY_T) * tray.tray(), "HDPE", COL["HDPE"], "ELECTRONICS", ex)
    R.add("TRAY_HANGER", frame((X_PISTON_REAR, 0, HULL_Z), Y, X) * tray.hanger(), "AL6061", COL["AL_BARE"], "ELECTRONICS", ex)
    R.add("TRAY_HANGER_SCREW", frame((X_PISTON_REAR + 3.0, 0, HULL_Z - 47.0), Y, X) * shcs(3, 8), "SS316", COL["SS"], "FASTENERS", ex, "ISO 4762 M3x8")
    # ESCs 2 rows x 4, long axis along X
    esc_z = ztop
    k = 0
    for xr in (-101.0, -48.0):
        for y in (-28.65, -9.55, 9.55, 28.65):
            loc = frame_at((-8.55, 17.85, -3.93), (xr + 25.65, y, esc_z), (0, 1, 0), (0, 0, 1))
            def ecol(i, s):
                return COL["ESC_SHRINK"] if s.volume > 600 else COL["PCB"] if s.volume > 50 else COL["COPPER"]
            vendor(R, f"ESC_{k}", "BESC30__BESC30-R3.STEP", loc, "ELECTRONICS", ecol, explode=ex, src="COTS Blue Robotics BESC30-R3")
            k += 1
    sp_z = esc_z + 7.3 + 0.2
    R.add("HEAT_SPREADER", Pos(-48.5, 0, sp_z + 1.5) * tray.spreader(), "AL6061", COL["AL_BARE"], "ELECTRONICS", ex)
    R.add("THERMAL_RING", frame((X_PISTON_REAR - 5.0, 0, HULL_Z), Y, X) * tray.ring(), "AL6061", COL["AL_BARE"], "ELECTRONICS", ex)
    for yb in (12.5, -12.5):
        R.add(f"THERMAL_BRIDGE_{'P' if yb > 0 else 'S'}", tray.bridge(sp_z + 3.0, y_c=yb), "AL6061", COL["AL_BARE"], "ELECTRONICS", ex)
        R.add(f"THERMAL_BRIDGE_SCREW_{'P' if yb > 0 else 'S'}", frame((-105.65, yb, 8.5), (0, 1, 0), (1, 0, 0)) * shcs(3, 10), "SS316",
              COL["SS"], "FASTENERS", ex, "ISO 4762 M3x10")
    for xx in (-100.0, -48.5, 3.0):
        for yy in (-40.1, 40.1):
            R.add(f"SPREADER_STANDOFF_{xx}_{yy}", Pos(xx, yy, esc_z + 3.75) * (Cylinder(3.0, 7.5) - Cylinder(1.7, 7.5)), "NYLON",
                  COL["NYLON"], "ELECTRONICS", ex, "PA66 spacer M3 x 7.5")
            R.add(f"SPREADER_SCREW_{xx}_{yy}", Pos(xx, yy, sp_z + 3.0) * shcs(3, 16), "SS316", COL["SS"], "FASTENERS", ex, "ISO 4762 M3x16")
            R.add(f"INSERT_TRAY_{xx}_{yy}", Pos(xx, yy, esc_z) * heatset(3, 5.7), "BRASS", COL["BRASS"], "FASTENERS", ex, "heat-set insert M3x5.7")
    # Pixhawk 6C Mini on 3M foam pad on the spreader
    px_loc = Pos(-48.5, 0, sp_z + 3.0 + 1.5 + 9.4)
    vendor(R, "PIXHAWK_6C_MINI", "PIXHAWK_6C_MINI__Pixhawk6c-mini-3D-CAD.stp", px_loc, "ELECTRONICS", COL["T200_CAN"], explode=ex,
           src="COTS Holybro Pixhawk 6C Mini")
    R.add("PIXHAWK_PAD", Pos(-48.5, 0, sp_z + 3.0 + 0.75) * Box(50.0, 36.0, 1.5), "EPDM", COL["RUBBER"], "ELECTRONICS", ex, "3M foam pad")
    # Jetson Orin Nano dev kit (modelled envelope, internals ESTIMATED)
    jx = 60.0
    jcol = dict(pcb=COL["PCB"], feet=COL["RUBBER"], module=COL["CHIP"], heatsink=COL["AL_BARE"], fan=COL["FAN"], conn=COL["AL_BARE"])
    for kname, shp in electronics.jetson().items():
        R.add(f"JETSON_{kname.upper()}", Pos(jx, 0, ztop) * shp, "JETSON", jcol[kname], "ELECTRONICS", ex,
              "Modelled: NVIDIA Jetson Orin Nano Dev Kit envelope 100x79x21 (internals ESTIMATED)")
    # bus bars + XT90 under the tray (rear)
    R.add("BUSBAR_POS", Pos(-60.0, 12.0, ztop - TRAY_T - 1.5) * electronics.busbar(), "COPPER", COL["COPPER"], "ELECTRONICS", ex)
    R.add("BUSBAR_NEG", Pos(-60.0, -12.0, ztop - TRAY_T - 1.5) * electronics.busbar(), "COPPER", COL["COPPER"], "ELECTRONICS", ex)
    for yy in (20.0, -20.0):
        R.add(f"XT90_{yy}", Pos(5.0, yy, ztop - TRAY_T - 5.45 - 0.5) * electronics.xt90(), "NYLON", COL["XT90"], "ELECTRONICS", ex, "Amass XT90")
    # forward camera on tilt mount + servo on the tray tongue
    fcam = frame_at((16.0, 23.35, -16.0), (X_DOME_CENTRE + 2.3, 0, HULL_Z), (0, -1, 0), (0, 0, 1))
    vendor(R, "FWD_CAMERA", "CAMERA_LOWLIGHT__LOW-LIGHT-HD-USB-CAMERA-R1.STEP", fcam, "ELECTRONICS", ccol, explode=(-300, 0, 0))
    tilt = frame_at((0.0, 0.0, 0.0), ((fcam * Pos(16.0, -6.5, -16.0)).position), (0, -1, 0), (0, 0, 1))
    vendor(R, "CAM_TILT_MOUNT", "CAMTILT_MOUNT__CAMTILT-P-LOW-LIGHT-HD-USB-R7.STEP", tilt, "ELECTRONICS", COL["T200_BODY"], explode=ex)
    R.add("TILT_SERVO", Pos(X_DOME_CENTRE - 38.0, 31.0, HULL_Z) * Rot(90, 0, 0) * electronics.servo(), "NYLON", COL["T200_CAN"],
          "ELECTRONICS", ex, "Hitec HS-5055MG (from datasheet)")

    # =================================================================== FOAM, RODS, BALLAST
    for i in range(3):
        R.add(f"FOAM_{['AFT', 'MID', 'FWD'][i]}", foam_block.make(i), "FOAM", COL["FOAM"], "FOAM_BALLAST", (0, 0, 230))
    for x in ROD_X:
        R.add(f"FOAM_ROD_{x}", Pos(x, 0, ROD_Z) * Rot(90, 0, 0) * foam_rod.rod(), "NYLON", COL["NYLON"], "FOAM_BALLAST", (0, 0, 230),
              "PA6 rod Ø8 M8 ends")
        for sy in (1, -1):
            R.add(f"WING_{x}_{sy}", frame((x, sy * (SIDE_Y_OUT + 1.6), ROD_Z), (0, 0, 1), (0, sy, 0)) * Rot(0, 0, 90) * foam_rod.wing_nut(),
                  "NYLON", COL["NYLON"], "FOAM_BALLAST", (0, sy * 40, 230), "DIN 315 M8 nylon")
            R.add(f"WING_W_{x}_{sy}", frame((x, sy * SIDE_Y_OUT, ROD_Z), (0, 0, 1), (0, sy, 0)) * washer(8), "NYLON", COL["NYLON"],
                  "FOAM_BALLAST", (0, sy * 40, 230), "ISO 7089 M8 nylon")
    bp = ballast_plate.make()
    for sy, nm in ((1, "P"), (-1, "S")):
        for x in BALLAST["xs"]:
            R.add(f"BALLAST_{nm}_{x}", Pos(x, sy * BALLAST["y"], BALLAST["z"]) * bp, "SS316", COL["SS"], "FOAM_BALLAST", (0, sy * 200, 0),
                  "SS316 38x15x44")
            bolt_stack(R, f"BALLAST_{nm}_{x}", 5, 16, (x, sy * SIDE_Y_IN, -127.5), (0, sy, 0), 10.0, "FASTENERS", nut=False,
                       explode=(0, sy * 200, 0))

    # =================================================================== CABLES
    if with_cables:
        add_cables(R, pen_tip)
    return R


CABLE_PTS = {}

def add_cables(R, tip):
    """Swept-tube cables (allowed simplification) along the harness routes."""
    def put(name, pts, d, col=COL["CABLE"]):
        CABLE_PTS[name] = (pts, d)
        if R is None:
            return
        try:
            R.add(f"CABLE_{name}", cable.cable(pts, d), "CABLE", col, "CABLES", (0, 0, 0), "cable route (swept)")
        except Exception as e:
            print("cable fail", name, e)

    # ---- per side: feeders -> sleeved harness (Ø18) through the bulkhead windows -> fan-out tails to the penetrators
    for sy, side in ((1, "P"), (-1, "S")):
        HB = [(112.0, sy * 85.0, 20.0), (-165.0, sy * 85.0, 20.0), (-212.0, sy * 42.0, 42.0)]
        R_FAN = HB[-1]
        put(f"HARNESS_{side}", HB, 18.0)
        feeders = {}
        for nm, d in THRUSTERS.items():
            c = d["c"]; n = d["n"]
            sx = 1 if c[0] > 0 else -1
            if (1 if c[1] > 0 else -1) != sy:
                continue
            nose = (c[0] + 56.71 * n[0], c[1] + 56.71 * n[1], c[2] + 56.71 * n[2])
            if nm.startswith("V"):
                src = (nose[0], nose[1] - sy * 30.0, nose[2] + 4.0)
                feeders[nm] = ([src, (sx * 20.0, sy * 150.0, src[2]), (sx * 20.0, sy * 136.0, 60.0), (sx * 20.0, sy * 100.0, 60.0),
                                (sx * 20.0, sy * 85.0, 20.0)], 6.5)
            else:
                src = (nose[0], nose[1], nose[2] + 30.0)
                feeders[nm] = ([src, (sx * 128.0, sy * 110.0, 12.0), (sx * 112.0 if sx > 0 else -140.0, sy * 85.0, 20.0)], 6.5)
        s = tip[f"LIGHT_{side}_SRC"]
        feeders[f"LIGHT_{side}"] = ([s, (140.0, sy * 160.0, s[2]), (140.0, sy * 160.0, 103.0), (165.0, sy * 112.0, 103.0),
                                     (165.0, sy * 100.0, 80.0), (120.0, sy * 92.0, 50.0), (80.0, sy * 85.0, 32.0), (80.0, sy * 85.0, 20.0)], 4.5)
        if side == "P":
            s = tip["DVL_SRC"]
            feeders["DVL"] = ([s, (s[0], s[1] + 12.0, s[2]), (150.0, 160.0, -100.0), (128.0, 114.0, -60.0), (110.0, 85.0, -20.0),
                               (60.0, 85.0, -20.0), (60.0, 85.0, 20.0)], 4.5)
        else:
            s = tip["DOWNCAM_SRC"]
            feeders["DOWNCAM"] = ([s, (s[0], s[1], s[2] + 12.0), (150.0, -112.0, -30.0), (110.0, -85.0, -20.0), (60.0, -85.0, -20.0),
                                   (60.0, -85.0, 20.0)], 4.5)
        for nm, (pts, dd) in feeders.items():
            put(f"{nm}_FEED", pts, dd)
            tp = tip[nm]
            put(f"{nm}_TAIL", [R_FAN, (tp[0] - (40.0 if nm in ("VFL", "VFR") else 26.0), tp[1], tp[2]), tp], dd)
    for nm, sy in (("P", 1), ("S", -1)):
        a = tip[f"PODPWR_{nm}"]; b = tip[f"BATT_{nm}"]
        put(f"BATT_{nm}", [a, (a[0] - 15.0, a[1], a[2]), (-178.0, a[1] - sy * 10.0, -40.0), (b[0] - 15.0, b[1], b[2]), b], 8.5)

if __name__ == "__main__":
    import time
    t0 = time.time()
    R = build()
    print(len(R), "items", round(time.time() - t0, 1), "s")
