"""NEER-1 AUV — single source of every dimension (mm, kg, deg).
Origin = envelope centre. X forward, Y port, Z up.
Source tags: [SPEC] context-transfer geometry table; [V:<file>] measured from vendor STEP;
[DS] WTE datasheet Rev C.6; [CALC] derived in report/02_engineering.md; [D#] decision log.
"""
from math import sqrt, radians, cos, sin

# ---------------- envelope ----------------
ENV = (500.0, 500.0, 300.0)                      # [SPEC] L x W x H max incl. protrusions

# ---------------- materials (density g/cm3) ----------------
RHO = dict(HDPE=0.95, AL6061=2.70, SS316=7.99, ACRYLIC=1.19, PC=1.20, FOAM=0.288,
           NYLON=1.14, EPDM=1.15, BRASS=8.5, COPPER=8.96, PCB=1.85, PEEK=1.31)

# ---------------- main hull (4" WTE) ----------------
HULL_Y, HULL_Z = 0.0, 38.0                       # [SPEC] axis
HULL_X_REAR, HULL_X_FRONT = -130.0, 170.0        # [SPEC] acrylic tube ends (300 long)
TUBE4_OD, TUBE4_ID = 114.3, 101.6                # [V:BR-101052-300 RevB]
FL4_OVERALL, FL4_SHOULDER = 27.0, 19.35          # [V:BR-101040 RevC] tube end abuts shoulder
FL4_PROUD = FL4_OVERALL - FL4_SHOULDER           # 7.65
FL4_BORE = 88.5                                  # [V] flange bore dia
CAP4_PLATE, CAP4_SPIGOT = 6.0, 4.0               # [V:WTE4-M-END-CAP-18-HOLE-R2]
DOME4_H, DOME4_RI, DOME4_SPH_C = 49.3, 43.5, 2.05  # [V:WTE4-P-DOME-R4] height, inner R, sphere centre above base
X_FRONT_FACE = HULL_X_FRONT + FL4_PROUD          # 177.65 dome base / ring seat
X_REAR_FACE = HULL_X_REAR - FL4_PROUD            # -137.65 cap inner plate face
X_CAP_OUT = X_REAR_FACE - CAP4_PLATE             # -143.65
X_DOME_TIP = X_FRONT_FACE + DOME4_H              # 226.95
X_DOME_CENTRE = X_FRONT_FACE + DOME4_SPH_C       # 179.70 camera entrance pupil target
X_PISTON_REAR = HULL_X_REAR + FL4_SHOULDER       # -110.65 inner end of rear flange
X_PISTON_FRONT = HULL_X_FRONT - FL4_SHOULDER     # 150.65

# rear-cap hole table [V] (cap local, viewed from astern: u = -Y, v = +Z)
CAP_INNER_R, CAP_OUTER_R, CAP_O270_R = 19.45, 37.57, 37.05
PEN_MAP = {  # hole -> device  [D5]
    "O105": "VFL", "O135": "VRL", "O165": "FL", "O195": "RL", "O225": "BATT_P",
    "O75": "VFR", "O45": "VRR", "O15": "FR", "O345": "RR", "O315": "BATT_S",
    "O270": "SPARE", "I180": "LIGHT_P", "I0": "LIGHT_S", "I240": "DVL", "I300": "DOWNCAM",
    "I60": "KILL", "I120": "VENT", "C": "BAR30"}

def cap_hole_uv(name):
    if name == "C":
        return (0.0, 0.0)
    r = CAP_INNER_R if name[0] == "I" else (CAP_O270_R if name == "O270" else CAP_OUTER_R)
    a = radians(float(name[1:]))
    return (r * cos(a), r * sin(a))

def cap_hole_yz(name):
    u, v = cap_hole_uv(name)
    return (-u, HULL_Z + v)                       # world (Y, Z)

# ---------------- battery pods (3" WTE) ----------------
POD_Y, POD_Z = 60.0, -95.0                       # [SPEC] +-Y
POD_X_HALF = 120.0                               # [SPEC] tube 240
TUBE3_OD, TUBE3_ID = 86.5, 79.0                  # [V:BR-106278-240 RevB]
FL3_OVERALL, FL3_SHOULDER = 27.0, 19.35          # [V:BR-100416 RevC]
FL3_PROUD = FL3_OVERALL - FL3_SHOULDER
CAP3_T = 6.0                                     # [V]
POD_CAP_HOLES = {"POWER": 135, "VENT": 225, "BLANK_A": 45, "BLANK_B": 315}  # [V] r=18 @45deg, cap local angle
POD_CAP_HOLE_R = 18.0
BATT_D, BATT_L = 75.0, 141.0                     # [V:BATTERY-LI-4S-18AH-R1]

# ---------------- down-camera pod (2" WTE, custom 60 mm tube) ----------------
DCAM_X, DCAM_Y = 180.0, -40.0                    # [SPEC 172] -> 180 [CALC] clamp bolts clear stbd pod cap
DCAM_WINDOW_Z = -143.0                           # [SPEC] outer face of window
TUBE2_OD, TUBE2_L = 58.0, 60.0                   # [V] OD; [D2] cut length
WIN2_T = 6.35                                    # [V:WTE2-P-END-CAP-R2]
FL2_OVERALL, FL2_SHOULDER = 21.5, 13.85          # [V:BR-102922-998 RevB]
FL2_PROUD = FL2_OVERALL - FL2_SHOULDER           # 7.65

# ---------------- thrusters ----------------
T200_BB_CX = -10.69                              # [V] local X of bbox centre (nose cone at -67.4)
T200_PAD = 49.0                                  # [V] pad plane distance from axis
T200_M6_X = 5.25                                 # [V] pad hole-pattern centre (local X)
T200_M3 = [(-4.25, 0.0), (14.75, 0.0), (5.25, 9.5), (5.25, -9.5)]   # [V] local (X, Y) on pad
S2 = sqrt(0.5)
# centre (bbox centre) and nose-cone direction n (force on vehicle for +1 command) [SPEC]
THRUSTERS = {
    "FL": dict(c=(172.0, 165.0, -24.0), n=(-S2, S2, 0.0), hand="CW"),
    "FR": dict(c=(172.0, -165.0, -24.0), n=(-S2, -S2, 0.0), hand="CCW"),
    "RL": dict(c=(-172.0, 165.0, -24.0), n=(S2, S2, 0.0), hand="CCW"),
    "RR": dict(c=(-172.0, -165.0, -24.0), n=(S2, -S2, 0.0), hand="CW"),
    "VFL": dict(c=(55.0, 195.0, 62.0), n=(0.0, 0.0, -1.0), hand="CW"),
    "VFR": dict(c=(55.0, -195.0, 62.0), n=(0.0, 0.0, -1.0), hand="CCW"),
    "VRL": dict(c=(-55.0, 195.0, 62.0), n=(0.0, 0.0, -1.0), hand="CCW"),
    "VRR": dict(c=(-55.0, -195.0, 62.0), n=(0.0, 0.0, -1.0), hand="CW"),
}
# pad (mount face) direction: vectored = up [D1 rev.], vertical = inboard [D1]
def pad_dir(name):
    if name.startswith("V"):
        return (0.0, -1.0 if THRUSTERS[name]["c"][1] > 0 else 1.0, 0.0)
    return (0.0, 0.0, 1.0)

# ---------------- HDPE frame ----------------
T_PLATE = 10.0                                   # [SPEC] HDPE sheet
SIDE_Y_IN, SIDE_Y_OUT = 120.0, 130.0             # [SPEC]
SIDE_LOW_X, SIDE_LOW_Z0, SIDE_LOW_Z1 = 122.0, -148.0, 31.0
SIDE_WING_X, SIDE_WING_Z1 = 212.0, 135.0             # [SPEC 205] -> 212: land for light-clamp screws
SIDE_LWIN = [(-75.0, -15.0), (15.0, 75.0)]       # [SPEC] lower windows X ranges
SIDE_LWIN_Z = (-112.0, -38.0)
SIDE_UWIN_X, SIDE_UWIN_Z = 70.0, (45.0, 103.0)
SIDE_HANDLE = [(140.0, 190.0), (-190.0, -140.0)]
SIDE_HANDLE_Z = (92.0, 114.0)
SIDE_BALLAST_SLOT = ((0.0, 112.0), (-130.5, -124.5))  # [CALC] 6.0 wide (M5 clearance 5.5 + 0.5)
CUTTER_R = 3.0                                   # [CALC] 6 mm router bit -> min inside corner R3
OUTER_FILLET = 8.0                               # [CALC] handling / stress relief
BOLT_HOLE_M5 = 5.5                               # ISO 273 medium
BOLT_HOLE_M4 = 4.5
BOLT_HOLE_M3 = 3.4
BOLT_HOLE_M6 = 6.6
ROD_HOLE = 8.6                                   # [SPEC] Ø8 nylon rod
ROD_X = [-150.0, -20.0, 20.0, 150.0]             # [CALC] moved +-40 -> +-20 (wing-nut vs web clearance)
ROD_Z = 124.0                                    # [SPEC]
BULK_X = [(85.0, 95.0), (-95.0, -85.0)]          # [SPEC]
BULK_Z = (-148.0, 92.0)
BULK_SADDLE_R = 58.5                             # [SPEC] hull R57.15 + 1.35 (liner 1.5 compressed 0.15)
BULK_BATT_R = 45.0                               # [SPEC] pod R43.25 + liner
BULK_WIN_Y, BULK_WIN_Z = (68.0, 95.0), (-35.0, 77.0)   # [CALC] outer edge 110 -> 95 (angle bolt land)
STRAP_Y, STRAP_Z = 85.0, (92.0, 110.0)           # [SPEC]/[CALC] top 108 -> 110 for 2d edge distance
LINER_T_HULL = 2.0                               # [CALC] closed-cell neoprene 2.0 -> 1.35 (32%)
LINER_T_POD = 2.0                                # [CALC] closed-cell neoprene 2.0 -> 1.75 (12.5%)
ANGLE_Z = [-136.0, -45.0, 10.0, 65.0]            # [CALC] bulkhead-side plate angle stations
KEEL = dict(x=(95.0, 222.0), z=(-128.0, -30.0), t=10.0)   # [SPEC] front 215 -> 222 for clamp bolt

# thruster mounts [D1]
VWEB_T = 16.0                                    # [CALC] web 16 thick: Y 130->146 = pad plane
VWEB_HALF_X, VWEB_Z = 22.0, (36.0, 118.5)
ARM_Z = (25.0, 35.0)                             # pad-up corner arms (pad plane Z -24+49 = 25)

# foam
FOAM_Z = (92.0, 148.0)                           # [SPEC]
FOAM_Y = 119.0
FOAM_X = [(-205.0, -106.0), (-83.0, 83.0), (106.0, 205.0)]   # [CALC] ends to +-205 (+0.27 L), clear fishplate bolts
FOAM_EDGE_R = 3.0

# ballast [SPEC] centres, [CALC] size 38x15x44 = 200.4 g SS316
BALLAST = dict(xs=[38.0, 78.0], y=138.0, z=-125.0, size=(38.0, 15.0, 44.0))   # [CALC] X60 pair removed -> trim kit

# lights [SPEC]
LIGHT_Y, LIGHT_Z, LIGHT_X_FRONT = 160.0, 64.0, 229.0

# DVL [SPEC]
DVL_X, DVL_Y, DVL_Z_FACE, DVL_H = 180.0, 40.0, -142.84, 24.84   # X 172 -> 180 (matches down-cam)

# electronics (hull-local z = Z - HULL_Z)
TRAY_T = 6.0
TRAY_Z_TOP = -18.5 + HULL_Z                      # [CALC] chord 2*sqrt(50.8^2-24.5^2)=89 at underside
TRAY_X = (X_PISTON_REAR + 6.0, 140.0)
JETSON = (100.0, 79.0, 21.0)                     # NVIDIA published envelope (internals ESTIMATED)
