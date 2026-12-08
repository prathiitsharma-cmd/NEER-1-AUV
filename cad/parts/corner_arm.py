"""Vectored-thruster corner arm (4x), HDPE 10 mm horizontal plate at Z 25-35.
The T200 hangs pad-up beneath it (pad plane Z = -24 + 49 = 25). Coords (u, v) = (X, Y). [D1]
Outline = convex hull of a 51 x 24.5 rail along the side-plate face and the pad patch,
kept outboard of |Y| = 130.5 so it clears the side-plate wing (Z >= 31)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from params import *
from parts.profile2d import poly, circ, plate

def _P(name):
    c = THRUSTERS[name]["c"]; n = THRUSTERS[name]["n"]
    ax = (-n[0], -n[1]); pr = (-ax[1], ax[0])
    return lambda s, t: (c[0] + s * ax[0] + t * pr[0], c[1] + s * ax[1] + t * pr[1])

def pad_pts(name):
    P = _P(name)
    out = []
    for (x, y), d in [((T200_M6_X, 0.0), BOLT_HOLE_M6)] + [(p, BOLT_HOLE_M3) for p in T200_M3]:
        u, v = P(x - T200_BB_CX, y)
        out.append((u, v, d))
    return out

def angle_holes(name):
    c = THRUSTERS[name]["c"]
    sx, sy = (1 if c[0] > 0 else -1), (1 if c[1] > 0 else -1)
    return [(sx * 135.5, sy * 143.0), (sx * 162.5, sy * 143.0)]

def _hull(pts):
    pts = sorted(set(pts))
    def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, hi = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], p) <= 0: hi.pop()
        hi.append(p)
    return lo[:-1] + hi[:-1]

def outline(name):
    c = THRUSTERS[name]["c"]
    sx, sy = (1 if c[0] > 0 else -1), (1 if c[1] > 0 else -1)
    P = _P(name)
    # pad patch: s -12..33, t chosen per side so the patch stays outboard of |Y| 130.5
    patch = []
    for s in (-12.0, 33.0):
        for t in (-21.0, 21.0):
            u, v = P(s, t)
            if sy * v < 131.0:     # clip toward the vehicle: shrink t until |Y| >= 131
                for tt in [t * k / 20 for k in range(20, -1, -1)]:
                    u, v = P(s, tt)
                    if sy * v >= 131.0:
                        break
            patch.append((round(u, 3), round(v, 3)))
    rail = [(sx * 126.0, sy * 130.5), (sx * 177.0, sy * 130.5), (sx * 177.0, sy * 155.0), (sx * 126.0, sy * 155.0)]
    return _hull(patch + rail)

def profile(name="FL"):
    s = poly(outline(name), r=5.0)
    for (u, v, d) in pad_pts(name):
        s -= circ(u, v, d / 2)
    for (u, v) in angle_holes(name):
        s -= circ(u, v, 6.3 / 2)        # M5 heat-set insert bore
    return s

def make(name="FL"):
    return plate(profile(name), ARM_Z[1] - ARM_Z[0])
