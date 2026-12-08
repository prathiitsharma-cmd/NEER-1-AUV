"""Mass properties vs budget. Fresh water 1000 kg/m3 (spec basis); also 996 (pool 28 C) and 1025 (sea).
Policy: vendor parts -> max(published mass, STEP volume x density) (conservative for buoyancy).
Sealed housings displace their outer envelope; parts inside them contribute mass only."""
import sys, os, json
from math import pi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from params import *
from build123d import CenterOf, Vector, Cylinder, Pos, Rot, Sphere, Box
from lib import ROOT

OUT = os.path.join(ROOT, "out")

# published masses (kg) per vendor base name prefix -> (air mass, displaced volume L or None, source)
PUB = {
    "T200_": (0.344, 0.188, "Blue Robotics T200 page: 344 g air / 156 g water (with 1 m cable)"),
    "HULL_TUBE": (0.746, None, "WTE datasheet C.6"),
    "FLANGE4_": (0.107, None, "WTE datasheet C.6"),
    "DOME4": (0.066, None, "WTE datasheet C.6 81 g dome+ring, split by STEP volume"),
    "DOME4_RING": (0.015, None, "WTE datasheet C.6"),
    "ENDCAP4_18H": (0.196, None, "WTE datasheet C.6"),
    "POD_P_TUBE": (0.598, None, "STEP 221.5 cm3 x 2.70 (datasheet 530 g; heavier used)"),
    "POD_S_TUBE": (0.598, None, "STEP 221.5 cm3 x 2.70 (datasheet 530 g; heavier used)"),
    "POD_P_FLANGE": (0.081, None, "WTE datasheet C.6"), "POD_S_FLANGE": (0.081, None, "WTE datasheet C.6"),
    "POD_P_CAP_FWD": (0.102, None, "WTE datasheet C.6"), "POD_S_CAP_FWD": (0.102, None, "WTE datasheet C.6"),
    "POD_P_CAP_AFT": (0.097, None, "WTE datasheet C.6"), "POD_S_CAP_AFT": (0.097, None, "WTE datasheet C.6"),
    "BATTERY_": (1.20, None, "ESTIMATED (spec 1.2 kg; vendor page mass to be confirmed)"),
    "DVL_A50": (0.170, 0.065, "Water Linked: 170 g air / 105 g water"),
    "LUMEN_": (0.118, 0.068, "Blue Robotics Lumen: 118 g air / 50 g water"),
    "FWD_CAMERA": (0.017, None, "Blue Robotics: 17 g with cable"), "DCAM_CAMERA": (0.017, None, "Blue Robotics: 17 g"),
}
DENS = dict(HDPE=0.95, AL6061=2.70, SS316=7.99, ACRYLIC=1.19, PC=1.20, FOAM=0.288, NYLON=1.14, EPDM=1.15, BRASS=8.5,
            COPPER=8.96, CABLE=1.45, JETSON=1.9, VENDOR=2.70)

COLDENS = {"ACRYLIC": 1.19, "PC_CLEAR": 1.19, "T200_BODY": 1.20, "PEEK": 1.31, "ANOD": 2.70, "POD_AL": 2.70, "AL_BARE": 2.70,
           "SS": 7.99, "RUBBER": 1.15, "PCB": 1.85, "LENS": 1.20, "LIGHT_LENS": 1.19, "BRASS": 8.5, "COPPER": 8.96,
           "CABLE": 1.45, "KILL": 1.20, "T200_CAN": 1.60, "ESC_SHRINK": 1.40, "BATT": 2.0, "XT90": 1.14, "CHIP": 2.3}

def pub_key(name):
    if "SCREW" in name:
        return None
    base = name.split("__")[0]
    best = None
    for k in PUB:
        if k.endswith("_"):
            ok = base.startswith(k)
        else:
            ok = base == k or base.startswith(k + "_FWD") or base.startswith(k + "_AFT") or base == k
        if ok and (best is None or len(k) > len(best)):
            best = k
    return best

def is_internal(n, g):
    if g == "ELECTRONICS":
        return True
    keys = ("BATTERY_", "DCAM_CAMERA", "DCAM_HOLDER", "WLNUT_", "_NUT_", "DCAM_NUT", "SPREADER_", "TRAY_HANGER_SCREW", "ORING")
    return any(k in n for k in keys)

def is_enclosure(n):
    keys = ("HULL_TUBE", "FLANGE4_", "DOME4__", "ENDCAP4_18H", "CAP4_SCREW", "POD_P_TUBE", "POD_S_TUBE", "POD_P_FLANGE", "POD_S_FLANGE",
            "POD_P_CAP", "POD_S_CAP", "DCAM_TUBE", "DCAM_FLANGE", "DCAM_WINDOW", "DCAM_CAP", "DOME4")
    return any(n.startswith(k) for k in keys) and not n.startswith("DOME4_RING") and "SCREW" not in n.replace("CAP4_SCREW", "")

def envelopes():
    """(name, volume mm3, centroid) of the sealed displacement envelopes."""
    out = []
    hull = Pos(0, 0, HULL_Z) * Rot(0, 90, 0) * Cylinder(TUBE4_OD / 2, X_FRONT_FACE - X_CAP_OUT)
    hull = Pos((X_FRONT_FACE + X_CAP_OUT) / 2, 0, 0) * hull
    dome = Pos(X_DOME_CENTRE, 0, HULL_Z) * Sphere(DOME4_RI + 3.75)
    dome = dome & (Pos(X_FRONT_FACE + 100, 0, HULL_Z) * Box(200, 200, 200))
    for nm, s in (("hull", hull), ("dome", dome)):
        out.append((nm, s.volume, s.center(CenterOf.MASS)))
    for sy in (1, -1):
        L = 2 * (POD_X_HALF + FL3_PROUD + CAP3_T)
        tube = Pos(0, sy * POD_Y, POD_Z) * Rot(0, 90, 0) * Cylinder(TUBE3_OD / 2, 2 * POD_X_HALF)
        ends = [Pos(sx * (POD_X_HALF + (FL3_PROUD + CAP3_T) / 2), sy * POD_Y, POD_Z) * Rot(0, 90, 0) * Cylinder(88.9 / 2, FL3_PROUD + CAP3_T)
                for sx in (1, -1)]
        for i, s in enumerate([tube] + ends):
            out.append((f"pod{sy}_{i}", s.volume, s.center(CenterOf.MASS)))
    z0 = DCAM_WINDOW_Z
    dc = Pos(DCAM_X, DCAM_Y, (z0 + (-82.85 + FL2_OVERALL)) / 2) * Cylinder(TUBE2_OD / 2, (-82.85 + FL2_OVERALL) - z0)
    out.append(("dcam", dc.volume, dc.center(CenterOf.MASS)))
    return out

def run(R, rho_w=1.000):
    rows = []
    M = 0.0; Mc = Vector(0, 0, 0); Vd = 0.0; Vc = Vector(0, 0, 0)
    pub_used = {}
    # group vendor sub-items to split published mass by volume
    base_vol = {}
    for it in R:
        k = pub_key(it.name)
        if k:
            base = it.name.split("__")[0].rsplit("_s", 1)[0] if it.name.startswith("T200_") else it.name.split("__")[0]
            base_vol.setdefault((k, base), 0.0)
            base_vol[(k, base)] += it.shape.volume
    for it in R:
        v = it.shape.volume                     # mm3
        c = it.shape.center(CenterOf.MASS)
        key = pub_key(it.name)
        if key:
            base = it.name.split("__")[0].rsplit("_s", 1)[0] if it.name.startswith("T200_") else it.name.split("__")[0]
            frac = v / base_vol[(key, base)] if base_vol[(key, base)] > 0 else 1.0
            m_pub, vd_pub, src = PUB[key]
            m_step = v * 1e-6 * DENS["VENDOR"] if key.startswith(("POD", "FLANGE", "ENDCAP")) else 0.0
            m = max(m_pub * frac, m_step)
            vdisp = (vd_pub * 1e6 * frac) if vd_pub else None
        else:
            dens = DENS.get(it.mat, 2.7)
            if it.mat == "VENDOR":
                from lib import COL as _C
                ck = next((k for k, v in _C.items() if v == it.col), None)
                dens = COLDENS.get(ck, 2.7)
            vendor_cable = it.name.startswith("CABLE_") and not it.name.startswith(("CABLE_BATT", "CABLE_HARNESS"))
            if vendor_cable:
                dens = 0.0                     # cable is inside the vendor's published air/water weight (T200, Lumen, DVL, camera)
            m = v * 1e-6 * dens               # kg (v mm3 * g/cm3 /1e6 -> kg)
            vdisp = None
            src = f"{it.mat} {dens} g/cm3"
        if it.name.startswith("CABLE_HARNESS"):
            m, src = 0.030, "PET braided sleeve Ø18, flooded (cables counted in vendor weights)"
        if is_internal(it.name, it.group) or is_enclosure(it.name) or (it.name.startswith("CABLE_") and not it.name.startswith("CABLE_BATT")):
            vd = 0.0
        else:
            vd = vdisp if vdisp is not None else v
        M += m; Mc += c * m
        Vd += vd; Vc += c * vd
        rows.append(dict(name=it.name, group=it.group, mass_kg=round(m, 5), disp_cm3=round(vd / 1000, 2),
                         c=[round(c.X, 1), round(c.Y, 1), round(c.Z, 1)], src=src))
    for nm, v, c in envelopes():
        Vd += v; Vc += c * v
        rows.append(dict(name=f"ENVELOPE_{nm}", group="ENVELOPE", mass_kg=0.0, disp_cm3=round(v / 1000, 2),
                         c=[round(c.X, 1), round(c.Y, 1), round(c.Z, 1)], src="sealed displacement"))
    cg = Mc / M; cb = Vc / Vd
    res = dict(mass_kg=round(M, 3), disp_L=round(Vd / 1e6, 3), net_buoy_kg=round(Vd / 1e6 * rho_w - M, 3),
               net_buoy_pool_kg=round(Vd / 1e6 * 0.996 - M, 3), net_buoy_sea_kg=round(Vd / 1e6 * 1.025 - M, 3),
               CG=[round(cg.X, 1), round(cg.Y, 1), round(cg.Z, 1)], CB=[round(cb.X, 1), round(cb.Y, 1), round(cb.Z, 1)],
               BG_mm=round(cb.Z - cg.Z, 1))
    return res, rows

def by_group(rows):
    g = {}
    for r in rows:
        k = r["group"]
        a = g.setdefault(k, [0.0, 0.0])
        a[0] += r["mass_kg"]; a[1] += r["disp_cm3"] / 1000
    return {k: (round(v[0], 3), round(v[1], 3)) for k, v in g.items()}

if __name__ == "__main__":
    from assembly import build
    R = build()
    res, rows = run(R)
    json.dump(dict(summary=res, groups=by_group(rows), rows=rows), open(os.path.join(OUT, "massprops.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))
    for k, v in by_group(rows).items():
        print(f"  {k:14s} mass {v[0]:7.3f} kg  disp {v[1]:7.3f} L")
