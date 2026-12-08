"""Blender (bpy 5.3) renderer for NEER-1 GLBs.
python3 render.py <glb> <out.png> <view: iso|top|front|side|iso_rear> [W H samples] [--arrows] [--xray]
Orthographic cameras; finishes from spec §7 colour table."""
import sys, os, math, json
import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lib import COL, FINISH
from params import THRUSTERS

args = [a for a in sys.argv[1:] if not a.startswith("--")]
flags = [a for a in sys.argv[1:] if a.startswith("--")]
glb, out, view = args[0], args[1], args[2]
W = int(args[3]) if len(args) > 3 else 1920
H = int(args[4]) if len(args) > 4 else 1080
SPP = int(args[5]) if len(args) > 5 else 64

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)

def hex2lin(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]

# finish lookup by colour
col2key = {v.upper(): k for k, v in COL.items()}
ROUGH = {"HDPE": .82, "FOAM": .95, "ACRYLIC": .05, "PC_CLEAR": .05, "ANOD": .45, "POD_AL": .45, "AL_BARE": .35, "SS": .3,
         "T200_BODY": .5, "T200_CAN": .45, "RUBBER": .9, "LENS": .1, "LIGHT_LENS": .2, "BRASS": .35, "COPPER": .35, "PROP_CW": .45,
         "PROP_CCW": .45}
METAL = {"ANOD": .45, "POD_AL": .45, "AL_BARE": .5, "SS": .6, "BRASS": .8, "COPPER": .8}
ALPHA = {"ACRYLIC": .20, "PC_CLEAR": .28}
if "--xray" in flags:
    ALPHA.update({"FOAM": .25, "HDPE": .55})

mats = {}
def make_mat(key, hexc):
    if key in mats:
        return mats[key]
    m = bpy.data.materials.new(key)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*hex2lin(hexc), 1)
    b.inputs["Roughness"].default_value = ROUGH.get(key, .6)
    b.inputs["Metallic"].default_value = METAL.get(key, 0.0)
    a = ALPHA.get(key, 1.0)
    if a < 1:
        b.inputs["Alpha"].default_value = a
        try:
            m.surface_render_method = "BLENDED"
        except Exception:
            pass
    if key == "LIGHT_LENS":
        b.inputs["Emission Color"].default_value = (*hex2lin("#FFEEC0"), 1)
        b.inputs["Emission Strength"].default_value = 3.0
    mats[key] = m
    return m

def nearest_key(rgb):
    best, bk = 9, None
    for k, v in COL.items():
        c = hex2lin(v)
        d = sum((a - b) ** 2 for a, b in zip(c, rgb))
        if d < best:
            best, bk = d, k
    return bk

for ob in list(bpy.context.scene.objects):
    if ob.type != "MESH":
        continue
    for slot in ob.material_slots:
        m = slot.material
        if m is None:
            continue
        bc = m.node_tree.nodes.get("Principled BSDF") if m.use_nodes else None
        rgb = list(bc.inputs["Base Color"].default_value)[:3] if bc else list(m.diffuse_color)[:3]
        k = nearest_key(rgb)
        slot.material = make_mat(k, COL[k])
    ob.data.shade_flat() if False else None

# scene bounds
mn = Vector((1e9, 1e9, 1e9)); mx = Vector((-1e9, -1e9, -1e9))
for ob in bpy.context.scene.objects:
    if ob.type == "MESH":
        for c in ob.bound_box:
            w = ob.matrix_world @ Vector(c)
            mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
ctr = (mn + mx) / 2
size = (mx - mn)
print("bounds", mn, mx)

# thrust arrows (render overlay, not parts): green = force on vehicle for a +1 (forward-prop) command, orange = reverse
LABELS = {}
if "--arrows" in flags:
    am = make_mat("ARROW_F", "#1D9E75")
    ar = make_mat("ARROW_R", "#D85A30")
    def arrow(p, d, L, r, mat):
        d = Vector(d).normalized(); p = Vector(p)
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=L, location=p + d * L / 2)
        sh = bpy.context.active_object
        sh.rotation_mode = "QUATERNION"; sh.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)
        bpy.ops.mesh.primitive_cone_add(radius1=r * 2.6, depth=r * 6, location=p + d * (L + r * 3))
        hd = bpy.context.active_object
        hd.rotation_mode = "QUATERNION"; hd.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)
        for o in (sh, hd):
            o.data.materials.append(mat)
    for nm, dd in THRUSTERS.items():
        c = Vector([v / 1000 for v in dd["c"]]); n = Vector(dd["n"])
        arrow(c + n * 0.060, n, 0.095, 0.0055, am)
        arrow(c - n * 0.050, -n, 0.040, 0.0040, ar)
        LABELS[nm] = c + n * 0.175
if "--cgcb" in flags:
    import json as _j
    mp = _j.load(open(os.path.join(os.path.dirname(HERE), "out", "massprops.json")))["summary"]
    cg = Vector([v / 1000 for v in mp["CG"]]); cb = Vector([v / 1000 for v in mp["CB"]])
    mw = make_mat("CGW", "#FFFFFF"); mk = make_mat("CGK", "#111111"); mgb = make_mat("CBG", "#1D9E75")
    for i in range(8):   # CG: black/white quadrant sphere from 8 octants
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.012, location=cg, segments=24, ring_count=12)
        s = bpy.context.active_object
        sx, sy_, sz = (1 if i & 1 else -1), (1 if i & 2 else -1), (1 if i & 4 else -1)
        bpy.ops.object.modifier_add(type="BOOLEAN")
        bpy.ops.mesh.primitive_cube_add(size=0.012, location=cg + Vector((sx, sy_, sz)) * 0.006)
        cube = bpy.context.active_object; cube.hide_render = True
        s.modifiers[0].object = cube; s.modifiers[0].operation = "INTERSECT"
        s.data.materials.append(mw if (sx * sy_ * sz) > 0 else mk)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.012, location=cb, segments=24, ring_count=12)
    bpy.context.active_object.data.materials.append(mgb)
    LABELS["CG"] = cg + Vector((0, -0.02, -0.035)); LABELS["CB"] = cb + Vector((0, -0.02, 0.03))
    for ob in bpy.context.scene.objects:   # X-ray the frame so the markers read through it
        pass

# camera
cam_d = {"iso": (1, -1, 0.75), "iso_rear": (-1, 1, 0.75), "top": (0, 0, 1), "front": (1, 0, 0), "side": (0, -1, 0)}[view]
up = (0, 1, 0) if view == "top" else (0, 0, 1)
bpy.ops.object.camera_add()
cam = bpy.context.active_object
bpy.context.scene.camera = cam
cam.data.type = "ORTHO"
d = Vector(cam_d).normalized()
cam.location = ctr + d * 3.0
look = (ctr - cam.location).normalized()
upv = Vector(up)
right = look.cross(upv).normalized()
upv2 = right.cross(look).normalized()
from mathutils import Matrix
rot = Matrix((right, upv2, -look)).transposed()
cam.rotation_euler = rot.to_euler()
# ortho scale: fit projected bbox
pts = []
for ob in bpy.context.scene.objects:
    if ob.type == "MESH" and not ob.hide_render:
        pts += [ob.matrix_world @ Vector(c) for c in ob.bound_box]
us = [(p - ctr).dot(right) for p in pts]; vs = [(p - ctr).dot(upv2) for p in pts]
wspan, hspan = max(us) - min(us), max(vs) - min(vs)
aspect = W / H
cam.data.ortho_scale = max(wspan, hspan * aspect) * 1.08
cam.location += right * (max(us) + min(us)) / 2 + upv2 * (max(vs) + min(vs)) / 2
cam.data.clip_start = 0.01; cam.data.clip_end = 10

# lights: key, fill, rim (area) + soft world
def area(loc, energy, size=1.5):
    bpy.ops.object.light_add(type="AREA", location=loc)
    L = bpy.context.active_object
    L.data.energy = energy; L.data.size = size
    dv = (ctr - L.location).normalized()
    L.rotation_euler = Vector((0, 0, -1)).rotation_difference(dv).to_euler()
area(ctr + Vector((1.6, -1.8, 2.0)), 105)
area(ctr + Vector((-1.8, -1.2, 0.8)), 45)
area(ctr + Vector((-0.5, 2.0, 1.6)), 70)
area(ctr + Vector((1.5, 1.5, -1.2)), 25)
world = bpy.data.worlds.new("W"); bpy.context.scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.20

sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = SPP
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6
sc.cycles.transparent_max_bounces = 12
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.film_transparent = True
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA"
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
print("wrote", out)
if LABELS:
    from bpy_extras.object_utils import world_to_camera_view
    pos = {}
    for k, v in LABELS.items():
        q = world_to_camera_view(sc, cam, v)
        pos[k] = [q.x * W, (1 - q.y) * H]
    import json as _j
    _j.dump(pos, open(out + ".labels.json", "w"))
