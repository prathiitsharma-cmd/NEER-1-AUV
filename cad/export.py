"""Exports: assembly STEP AP214 (names, colours, hierarchy), per-part STEP, GLB (assembled + exploded), DXF flats."""
import sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build123d import Compound, Color, Pos, export_step, export_gltf, Unit, ExportDXF, Plane
from lib import ROOT

OUT = os.path.join(ROOT, "out")

def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

GROUP_ORDER = ["FRAME", "HULL", "PODS", "THRUSTERS", "SENSORS", "ELECTRONICS", "FOAM_BALLAST", "FASTENERS", "CABLES"]

def to_compound(R, exploded=False, scale=1.0, groups=None):
    kids = []
    for g in GROUP_ORDER:
        if groups and g not in groups:
            continue
        ch = []
        for it in R:
            if it.group != g:
                continue
            sh = it.shape
            if exploded and any(it.explode):
                sh = Pos(*(scale * v for v in it.explode)) * sh
            sh = sh.copy() if hasattr(sh, "copy") else sh
            sh.label = it.name
            sh.color = Color(*hex2rgb(it.col))
            ch.append(sh)
        if ch:
            kids.append(Compound(children=ch, label=g))
    return Compound(children=kids, label="NEER-1_AUV")

if __name__ == "__main__":
    from assembly import build
    os.makedirs(OUT, exist_ok=True)
    t0 = time.time()
    R = build()
    print("built", len(R), round(time.time() - t0))
    what = sys.argv[1:] or ["glb"]
    if "glb" in what:
        export_gltf(to_compound(R), os.path.join(OUT, "NEER-1_assembly.glb"), unit=Unit.MM, binary=True,
                    linear_deflection=0.02, angular_deflection=0.25)
        print("glb", round(time.time() - t0))
    if "glbx" in what:
        export_gltf(to_compound(R, exploded=True, scale=1.4), os.path.join(OUT, "NEER-1_exploded.glb"), unit=Unit.MM, binary=True,
                    linear_deflection=0.02, angular_deflection=0.25)
        print("glbx", round(time.time() - t0))
    if "step" in what:
        export_step(to_compound(R), os.path.join(OUT, "NEER-1_assembly.step"))
        print("step", round(time.time() - t0))
    # manifest of items for the renderer / report
    json.dump([dict(name=i.name, group=i.group, col=i.col, mat=i.mat, src=i.src, explode=list(i.explode)) for i in R],
              open(os.path.join(OUT, "items.json"), "w"), indent=0)


# ----------------------------------------------------------------- DXF flats + per-part STEP
def plate_defs():
    from parts import (side_plate, bulkhead, hull_strap, fishplate, vertical_web, corner_arm, keel, dvl_bracket,
                       dcam_clamp, light_bracket, tray)
    from params import T_PLATE
    return [  # (file stem, profile sketch, thickness, material, qty)
        ("SIDE_PLATE", side_plate.profile(), 10, "HDPE", 2),
        ("BULKHEAD_FWD", bulkhead.profile(True), 10, "HDPE", 1),
        ("BULKHEAD_AFT", bulkhead.profile(False), 10, "HDPE", 1),
        ("HULL_STRAP", hull_strap.profile(), 10, "HDPE", 2),
        ("VERTICAL_WEB", vertical_web.profile(), 16, "HDPE", 4),
        ("CORNER_ARM_FL_RR", corner_arm.profile("FL"), 10, "HDPE", 2),
        ("CORNER_ARM_FR_RL", corner_arm.profile("FR"), 10, "HDPE", 2),
        ("KEEL", keel.profile(), 10, "HDPE", 1),
        ("DVL_BRACKET", dvl_bracket.profile(), 10, "HDPE", 1),
        ("DCAM_CLAMP_BLOCK", dcam_clamp.profile("block"), 20, "HDPE", 1),
        ("DCAM_CLAMP_CAP", dcam_clamp.profile("cap"), 20, "HDPE", 1),
        ("LIGHT_CLAMP_LOWER", light_bracket.profile("lower"), 26, "HDPE", 2),
        ("LIGHT_CLAMP_CAP", light_bracket.profile("cap"), 26, "HDPE", 2),
        ("TRAY", tray.tray_profile(), 6, "HDPE", 1),
        ("FISHPLATE", fishplate.profile(), 3, "AL6061", 4),
        ("TRAY_HANGER", tray.hanger_profile(), 3, "AL6061", 1),
    ]

def export_flats():
    d = os.path.join(OUT, "dxf"); os.makedirs(d, exist_ok=True)
    rows = []
    for stem, prof, t, mat, q in plate_defs():
        ex = ExportDXF(unit=Unit.MM)
        ex.add_layer("CUT_OUTLINE")
        ex.add_shape(prof.faces()[0].outer_wire().edges() if len(prof.faces()) == 1 else prof.edges(), layer="CUT_OUTLINE")
        ex.add_layer("CUT_INNER")
        for f in prof.faces():
            for w in f.inner_wires():
                ex.add_shape(w.edges(), layer="CUT_INNER")
        fn = f"{stem}_{mat}_{t}mm_x{q}.dxf"
        ex.write(os.path.join(d, fn))
        rows.append((fn, stem, mat, t, q))
    return rows

SECONDARY = {}

def export_part_steps():
    from parts import (foam_block, foam_rod, ballast_plate, dcam_tube, tray, electronics, angle6061)
    from build123d import extrude
    d = os.path.join(OUT, "parts_step"); os.makedirs(d, exist_ok=True)
    from parts import (side_plate, bulkhead, hull_strap, fishplate, vertical_web, corner_arm, keel, dvl_bracket,
                       dcam_clamp, light_bracket)
    # finished parts (profile + secondary machining: cross holes, insert bores, counterbores, pockets), part-local frame
    made = {"SIDE_PLATE": side_plate.make, "BULKHEAD_FWD": lambda: bulkhead.make(True), "BULKHEAD_AFT": lambda: bulkhead.make(False),
            "HULL_STRAP": hull_strap.make, "VERTICAL_WEB": vertical_web.make, "CORNER_ARM_FL_RR": lambda: corner_arm.make("FL"),
            "CORNER_ARM_FR_RL": lambda: corner_arm.make("FR"), "KEEL": keel.make, "DVL_BRACKET": dvl_bracket.make,
            "DCAM_CLAMP_BLOCK": lambda: dcam_clamp.make("block"), "DCAM_CLAMP_CAP": lambda: dcam_clamp.make("cap"),
            "LIGHT_CLAMP_LOWER": lambda: light_bracket.make("lower", "P"), "LIGHT_CLAMP_CAP": lambda: light_bracket.make("cap"),
            "TRAY": tray.tray, "FISHPLATE": fishplate.make, "TRAY_HANGER": tray.hanger}
    defs = [(stem, made[stem]()) for stem, prof, t, mat, q in plate_defs()]
    defs = [(("LIGHT_CLAMP_LOWER_P" if s == "LIGHT_CLAMP_LOWER" else s), v) for s, v in defs]
    defs.append(("LIGHT_CLAMP_LOWER_S", light_bracket.make("lower", "S")))
    SECONDARY.clear()
    for stem, prof, t, mat, q in plate_defs():
        dv = extrude(prof, t).volume - made[stem]().volume
        if dv > 1.0:
            SECONDARY[stem] = round(dv / 1000, 2)
    defs += [("FOAM_AFT", foam_block.make(0)), ("FOAM_MID", foam_block.make(1)), ("FOAM_FWD", foam_block.make(2)),
             ("FOAM_ROD", foam_rod.rod()), ("WING_NUT_M8", foam_rod.wing_nut()), ("BALLAST_PLATE", ballast_plate.make()),
             ("DCAM_TUBE_60_CUSTOM", dcam_tube.make()), ("HEAT_SPREADER", tray.spreader()), ("THERMAL_RING", tray.ring()),
             ("ANGLE_25x25x3_L20", angle6061.make(20.0, [(15.0, 10.0)], [(11.5, 10.0)])),
             ("JETSON_ORIN_NANO_DEVKIT_ENVELOPE", Compound(list(electronics.jetson().values()))),
             ("SERVO_HS5055MG", electronics.servo()), ("XT90", electronics.xt90()), ("BUSBAR", electronics.busbar())]
    for stem, shp in defs:
        shp.label = stem
        export_step(shp, os.path.join(d, f"{stem}.step"))
    import json
    json.dump(SECONDARY, open(os.path.join(OUT, "secondary_ops.json"), "w"), indent=1)
    return [s for s, _ in defs]

if __name__ == "__main__" and "flats" in sys.argv[1:]:
    print(export_flats())
    print(export_part_steps())
