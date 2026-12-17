"""5 mm MDF stage platform for the XSP-36TV-family microscope + motorised LT60-LM stage.

Rev. D - "layer rotation" layout (confirmed possible on the real stage by the team):
  * XY stage (LY60-LM) untouched:  X knob RIGHT (h 11), Y knob FRONT (h 23).
  * LZ60 Z stage flipped 180 deg about the vertical axis on the XY top:
        Z knob LEFT (axis 12 mm behind centre, h 41.5), pointing -X.
  * RS60-L rotary stage back on top in its original (as-delivered) orientation:
        R fine knob FRONT (x -36, h 70.05).
  * All 4 motors axis-aligned ("unrolled"), standard 31.6 mm couplers; NO RM parts.

Stage model = manufacturer CAD (SELN PARTcommunity, LT60-LM real part geometry):
  overall 122.5 W x 100 D x 80 H mm at mid Z; table O60 centred on optical axis;
  knob axes in stage frame (z=0 = deck top = stage bottom, x right, y back, front=-y):
    X knob: line y=-42, z=11,    x -0.5..58   pointing +X
    Y knob: line x=-42, z=23,    y -58..0.5   pointing -Y
    Z knob: line y=+12, z=41.5,  x -71.5..-13 pointing -X   (180 deg flipped)
    R knob: line x=-36, z=70.05, y -39.7..-3  pointing -Y
  NEMA 17 17HS4401: 42.3 square x 40.5 long, boss O22 x 2, shaft O5 x 24, holes 31x31.
  Couplers: 31.6 mm (X, Y, R, Z) O18; shaft engagement 9 mm; knob tip -> motor face 46.6 mm.
  Plate (5 mm MDF) sits between knob and motor face: [face, face+5] toward the stage.

Wood frame:
  bench z = -55, deck top z = 0 (55 mm above bench), deck 5 mm MDF z -5..0.
  Deck 245 x 154: x -128..117, y -112..42. Optical axis / LT60 table centre = (0,0).
  Walls 5 mm MDF standing on the bench (z -55..-5), tabs 5 mm up into the deck:
    left  wall x -128..-123; right wall x 112..117; front wall y -112..-107.
    Right wall has a top relief notch (y -64..-20, z -13..-5) for the low X motor.
    Open back (+Y, toward microscope arm) - deck stops at y=+42 ahead of the arm.
  Stage: 4x O4.6 bolts on 50x50 (+/-25, +/-25), O52 light hole at (0,0).
  Motor plates (5 mm MDF, vertical, tabs into deck slots):
    X plate (YZ) x 99.6..104.6: y -70..-14, z -9..39; passes through deck notch
        x 92..117, y -70.5..-13.5 (open to right edge; bolts accessible below deck top).
    Y plate (XZ) y -104.6..-99.6: x -70..-14, z 0..44; tabs x -62..-52, -32..-22.
    R plate (XZ) y -86.3..-81.3: x -64..-8, z 0..97; tabs x -56..-46, -26..-16.
    Z plate (YZ) x -118.1..-113.1: y -16..40, z 0..70; tabs y -8..2, 22..32.
  Estimated microscope base: 220 x 140 x 35, x -110..110, y -60..80, top z=-20
  (bench 35 mm) - used for clearance checks only.
"""
import json
import os
from dataclasses import dataclass

import ezdxf
from ezdxf.enums import TextEntityAlignment
from shapely.geometry import Polygon, box, Point
from shapely.ops import unary_union
from shapely import affinity

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # manufacturing/wood
DXF_DIR = os.path.join(HERE, "dxf")
os.makedirs(DXF_DIR, exist_ok=True)

MDF_T = 5.0

# ------------------------------------------------------------------ frame / heights
BENCH_Z = -55.0          # bench level in stage frame (deck top z = 0)
DECK_Z0, DECK_Z1 = -5.0, 0.0
DECK_H = DECK_Z1 - BENCH_Z          # 55 mm
BASE_TOP_ABOVE_BENCH = 35.0
BASE_TOP_Z = BENCH_Z + BASE_TOP_ABOVE_BENCH   # -20
STAGE_HEIGHT_MIN, STAGE_HEIGHT_MAX = 80.0, 90.0   # catalog 80~90 (Z travel)

# ------------------------------------------------------------------ deck / walls
DECK_X0, DECK_X1 = -128.0, 117.0
DECK_Y0, DECK_Y1 = -112.0, 42.0
LEFT_WALL_X = (-128.0, -123.0)
RIGHT_WALL_X = (112.0, 117.0)
FRONT_WALL_Y = (-112.0, -107.0)
SIDE_TAB_Y = [(-95.0, -85.0), (12.0, 22.0)]     # 10 mm wide tabs (both side walls)
FRONT_TAB_X = [(-100.0, -88.0), (84.0, 96.0)]   # 12 mm wide tabs
RIGHT_WALL_NOTCH = ((-64.0, -20.0), (-13.0, -5.0))   # (y0,y1),(z0,z1) top relief for X motor
DECK_X_NOTCH = (92.0, 117.0, -70.5, -13.5)      # x0,x1,y0,y1 open to right edge (X plate + motor)

STAGE_HOLES = [(sx * 25.0, sy * 25.0) for sx in (-1, 1) for sy in (-1, 1)]
LIGHT_CENTER = (0.0, 0.0)
LIGHT_D = 52.0

# ------------------------------------------------------------------ estimated microscope
BASE_X0, BASE_X1 = -110.0, 110.0
BASE_Y0, BASE_Y1 = -60.0, 80.0
ARM_BOX = (-30.0, 35.0, 45.0, 85.0)   # x0,x1,y0,y1 (keep-out estimate; z >= base top)

# ------------------------------------------------------------------ knobs / motors (stage frame)
NEMA_HALF = 21.15
NEMA_LEN = 40.5
NEMA_HOLE = 15.5
NEMA_HOLE_D = 3.4
BOSS_D = 24.0
COUPLER_R = 9.0
COUPLER_LEN = 31.6
TIP_TO_FACE = 46.6        # knob tip -> motor face (plate 5 + gap 10 + coupler 31.6)

# X knob (right-low)
X_U, X_Z = -42.0, 11.0            # axis y, height above deck
X_TIP = 58.0
X_FACE = X_TIP + TIP_TO_FACE      # 104.6
X_PLATE_X = (X_FACE - MDF_T, X_FACE)          # 99.6..104.6
X_PANEL_Y = (-70.0, -14.0)
X_PANEL_Z = (-9.0, 39.0)
X_COUPLER = (X_TIP, X_TIP + COUPLER_LEN)      # 58..89.6
X_BODY_X = (X_FACE, X_FACE + NEMA_LEN)        # 104.6..144.6
X_TABS = []                                    # no tabs; deck notch

# Y knob (front-left)
Y_U, Y_Z = -42.0, 23.0            # axis x, height
Y_TIP = -58.0
Y_FACE = Y_TIP - TIP_TO_FACE      # -104.6
Y_PLATE_Y = (Y_FACE, Y_FACE + MDF_T)          # -104.6..-99.6
Y_PANEL_X = (-70.0, -14.0)
Y_PANEL_Z = (0.0, 44.0)
Y_TABS = [(-62.0, -52.0), (-32.0, -22.0)]
Y_COUPLER = (Y_TIP - COUPLER_LEN, Y_TIP)      # -89.6..-58
Y_BODY_Y = (Y_FACE - NEMA_LEN, Y_FACE)        # -144.6..-104.6

# R knob (front, high; R stage back in its as-delivered orientation)
R_U, R_Z = -36.0, 70.05
R_TIP = -39.7
R_FACE = R_TIP - TIP_TO_FACE      # -86.3
R_PLATE_Y = (R_FACE, R_FACE + MDF_T)          # -86.3..-81.3
R_PANEL_X = (-64.0, -8.0)
R_PANEL_Z = (0.0, 97.0)
R_TABS = [(-56.0, -46.0), (-26.0, -16.0)]
R_COUPLER = (R_TIP - COUPLER_LEN, R_TIP)      # -71.3..-39.7
R_BODY_Y = (R_FACE - NEMA_LEN, R_FACE)        # -126.3..-86.3

# Z knob (LEFT, flipped 180 deg on the XY top)
Z_U, Z_Z = 12.0, 41.5             # axis y, height
Z_TIP = -71.5
Z_FACE = Z_TIP - TIP_TO_FACE      # -118.1
Z_PLATE_X = (Z_FACE, Z_FACE + MDF_T)          # -118.1..-113.1
Z_PANEL_Y = (-16.0, 40.0)
Z_PANEL_Z = (0.0, 70.0)
Z_TABS = [(-8.0, 2.0), (22.0, 32.0)]
Z_COUPLER = (Z_TIP - COUPLER_LEN, Z_TIP)      # -103.1..-71.5
Z_BODY_X = (Z_FACE - NEMA_LEN, Z_FACE)        # -158.1..-118.1


def nema_holes(cu, cz):
    """4x NEMA17 bolt holes at 31 x 31 around (cu, cz) - unrolled (0 deg)."""
    return [(cu + sx * NEMA_HOLE, cz + sz * NEMA_HOLE) for sx in (-1, 1) for sz in (-1, 1)]


def circle_hole(poly, x, y, d):
    return poly.difference(Point(x, y).buffer(d / 2.0, quad_segs=48))


def rect_hole(poly, x0, y0, x1, y1):
    return poly.difference(box(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)))


@dataclass
class Part:
    key: str
    name: str
    qty: int
    material: str
    thickness: float
    poly: Polygon
    notes: str
    plane: str

    @property
    def w(self):
        b = self.poly.bounds
        return b[2] - b[0]

    @property
    def h(self):
        b = self.poly.bounds
        return b[3] - b[1]


def build_parts():
    parts = []

    # ================================================================ DECK
    deck = box(DECK_X0, DECK_Y0, DECK_X1, DECK_Y1)
    deck = circle_hole(deck, LIGHT_CENTER[0], LIGHT_CENTER[1], LIGHT_D)
    for hx, hy in STAGE_HOLES:
        deck = circle_hole(deck, hx, hy, 4.6)
    # wall tabs
    for y0, y1 in SIDE_TAB_Y:
        deck = rect_hole(deck, LEFT_WALL_X[0], y0, LEFT_WALL_X[1], y1)
        deck = rect_hole(deck, RIGHT_WALL_X[0], y0, RIGHT_WALL_X[1], y1)
    for x0, x1 in FRONT_TAB_X:
        deck = rect_hole(deck, x0, FRONT_WALL_Y[0], x1, FRONT_WALL_Y[1])
    # plate tab slots
    for x0, x1 in Y_TABS:
        deck = rect_hole(deck, x0, Y_PLATE_Y[0], x1, Y_PLATE_Y[1])
    for x0, x1 in R_TABS:
        deck = rect_hole(deck, x0, R_PLATE_Y[0], x1, R_PLATE_Y[1])
    for y0, y1 in Z_TABS:
        deck = rect_hole(deck, Z_PLATE_X[0], y0, Z_PLATE_X[1], y1)
    # X plate / motor notch (open to right edge)
    nx0, nx1, ny0, ny1 = DECK_X_NOTCH
    deck = rect_hole(deck, nx0, ny0, nx1, ny1)

    parts.append(Part("top_deck", "Top deck", 1, "MDF 5mm", MDF_T, deck,
                      "245 x 154 mm deck (x -128..117, y -112..42). O52 light hole at (0,0); 4x O4.6 stage holes on 50x50 at (+-25,+-25); 8 wall-tab slots; 6 plate-tab slots (Y,R,Z); open notch x 92..117, y -70.5..-13.5 at the right edge for plate X + low X motor. Counterbore/countersink the 4 stage holes from below.",
                      "XY"))

    # ================================================================ SIDE WALLS
    left = box(DECK_Y0, BENCH_Z, DECK_Y1, DECK_Z0)
    for y0, y1 in SIDE_TAB_Y:
        left = unary_union([left, box(y0, DECK_Z0, y1, DECK_Z1)])
    parts.append(Part("side_wall_left", "Side wall, LEFT", 1, "MDF 5mm", MDF_T, left,
                      "Left riser wall: 154 x 50 mm body + two 10 x 5 mm tabs (y -95..-85, 12..22). x -128..-123; stands on bench; 13 mm clear of base left edge (-110) and 4.9 mm clear of plate Z (-118.1..-113.1).",
                      "YZ"))

    right = box(DECK_Y0, BENCH_Z, DECK_Y1, DECK_Z0)
    for y0, y1 in SIDE_TAB_Y:
        right = unary_union([right, box(y0, DECK_Z0, y1, DECK_Z1)])
    (ry0, ry1), (rz0, rz1) = RIGHT_WALL_NOTCH
    right = right.difference(box(ry0, rz0, ry1, rz1))
    parts.append(Part("side_wall_right", "Side wall, RIGHT (notched)", 1, "MDF 5mm", MDF_T, right,
                      "Right riser wall: 154 x 50 mm body + two 10 x 5 mm tabs, with a top relief notch y -64..-20, z -13..-5 for the low X motor (body x 104.6..144.6 crosses the wall plane 5 mm below deck top). x 112..117; 2 mm clear of base right edge (110).",
                      "YZ"))

    # ================================================================ FRONT WALL
    front = box(LEFT_WALL_X[1], BENCH_Z, RIGHT_WALL_X[0], DECK_Z0)
    for x0, x1 in FRONT_TAB_X:
        front = unary_union([front, box(x0, DECK_Z0, x1, DECK_Z1)])
    parts.append(Part("front_wall", "Front wall", 1, "MDF 5mm", MDF_T, front,
                      "Front riser wall between the side walls: 235 x 50 mm body + two 12 x 5 mm tabs (x -100..-88, 84..96). y -112..-107; sits 47 mm ahead of base front estimate (-60); open back (+Y) stays free for microscope arm/base.",
                      "XZ"))

    # ================================================================ MOTOR PLATES
    # ---- X plate (right, plane YZ, passes through deck notch)
    px = box(X_PANEL_Y[0], X_PANEL_Z[0], X_PANEL_Y[1], X_PANEL_Z[1])
    px = circle_hole(px, X_U, X_Z, BOSS_D)
    for hy, hz in nema_holes(X_U, X_Z):
        px = circle_hole(px, hy, hz, NEMA_HOLE_D)
    parts.append(Part("motor_plate_X", "Motor plate X (right-low)", 1, "MDF 5mm", MDF_T, px,
                      "X-axis motor plate, plane x 99.6..104.6 (face 104.6): 56 x 48 mm panel (y -70..-14, z -9..39), no tabs - passes through the deck edge notch (x 92..117, y -70.5..-13.5) so lower M3 screws at z -4.5 are accessible. Axis (y -42, z 11): O24 boss + 4x O3.4 NEMA holes (y -57.5/-26.5, z -4.5/26.5).",
                      "YZ"))

    # ---- Y plate (front-left, plane XZ, tabs)
    py = box(Y_PANEL_X[0], Y_PANEL_Z[0], Y_PANEL_X[1], Y_PANEL_Z[1])
    for x0, x1 in Y_TABS:
        py = unary_union([py, box(x0, DECK_Z0, x1, DECK_Z1)])
    py = circle_hole(py, Y_U, Y_Z, BOSS_D)
    for hx, hz in nema_holes(Y_U, Y_Z):
        py = circle_hole(py, hx, hz, NEMA_HOLE_D)
    parts.append(Part("motor_plate_Y", "Motor plate Y (front-low)", 1, "MDF 5mm", MDF_T, py,
                      "Y-axis motor plate, plane y -104.6..-99.6 (face -104.6): 56 x 44 mm panel (x -70..-14, z 0..44) + two 10 x 5 tabs (x -62..-52, -32..-22) into the deck. Axis (x -42, z 23): O24 boss + 4x O3.4 NEMA holes (x -57.5/-26.5, z 7.5/38.5). Top z 44 clears R motor bottom z 48.9 by 4.9 mm.",
                      "XZ"))

    # ---- R plate (front-high, plane XZ, tabs)
    pr = box(R_PANEL_X[0], R_PANEL_Z[0], R_PANEL_X[1], R_PANEL_Z[1])
    for x0, x1 in R_TABS:
        pr = unary_union([pr, box(x0, DECK_Z0, x1, DECK_Z1)])
    pr = circle_hole(pr, R_U, R_Z, BOSS_D)
    for hx, hz in nema_holes(R_U, R_Z):
        pr = circle_hole(pr, hx, hz, NEMA_HOLE_D)
    parts.append(Part("motor_plate_R", "Motor plate R (front-high, R fine)", 1, "MDF 5mm", MDF_T, pr,
                      "R-axis (fine adjust) motor plate, plane y -86.3..-81.3 (face -86.3): 56 x 97 mm panel (x -64..-8, z 0..97) + two 10 x 5 tabs (x -56..-46, -26..-16). Axis (x -36, z 70.05): O24 boss + 4x O3.4 NEMA holes (x -51.5/-20.5, z 54.55/85.55). Sits 13.3 mm behind plate Y; clear of Y motor.",
                      "XZ"))

    # ---- Z plate (left, plane YZ, tabs)
    pz = box(Z_PANEL_Y[0], Z_PANEL_Z[0], Z_PANEL_Y[1], Z_PANEL_Z[1])
    for y0, y1 in Z_TABS:
        pz = unary_union([pz, box(y0, DECK_Z0, y1, DECK_Z1)])
    pz = circle_hole(pz, Z_U, Z_Z, BOSS_D)
    for hy, hz in nema_holes(Z_U, Z_Z):
        pz = circle_hole(pz, hy, hz, NEMA_HOLE_D)
    parts.append(Part("motor_plate_Z", "Motor plate Z (LEFT, flipped layer)", 1, "MDF 5mm", MDF_T, pz,
                      "Z-axis motor plate (Z stage flipped 180 deg -> knob LEFT), plane x -118.1..-113.1 (face -118.1): 56 x 70 mm panel (y -16..40, z 0..70) + two 10 x 5 tabs (y -8..2, 22..32). Axis (y 12, z 41.5): O24 boss + 4x O3.4 NEMA holes (y -3.5/27.5, z 26/57). 4.9 mm from left wall inner face (-123); 8.1 mm outside base left edge (-110) in X.",
                      "YZ"))

    meta = {
        "units": "mm",
        "revision": "Rev D",
        "layout": "Layer rotation: X->RIGHT, Y->FRONT, Z->LEFT (LZ60 flipped 180 deg), R->FRONT (RS60-L back in original orientation). All motors unrolled, standard 31.6 mm couplers.",
        "stage_frame": "x right, y back (+y = microscope arm), z up; z=0 deck top = LT60 stage bottom; optical axis/table centre at (0,0); bench z=-55.",
        "knobs": {
            "X": {"axis": "x", "perp_coord": X_U, "z": X_Z, "tip": X_TIP, "points": "+X (right)", "coupler_range": list(X_COUPLER), "face": X_FACE, "plate_range": list(X_PLATE_X), "body": {"x": list(X_BODY_X), "y": [X_U - NEMA_HALF, X_U + NEMA_HALF], "z": [X_Z - NEMA_HALF, X_Z + NEMA_HALF]}},
            "Y": {"axis": "y", "perp_coord": Y_U, "z": Y_Z, "tip": Y_TIP, "points": "-Y (front)", "coupler_range": list(Y_COUPLER), "face": Y_FACE, "plate_range": list(Y_PLATE_Y), "body": {"y": list(Y_BODY_Y), "x": [Y_U - NEMA_HALF, Y_U + NEMA_HALF], "z": [Y_Z - NEMA_HALF, Y_Z + NEMA_HALF]}},
            "R": {"axis": "y", "perp_coord": R_U, "z": R_Z, "tip": R_TIP, "points": "-Y (front)", "coupler_range": list(R_COUPLER), "face": R_FACE, "plate_range": list(R_PLATE_Y), "body": {"y": list(R_BODY_Y), "x": [R_U - NEMA_HALF, R_U + NEMA_HALF], "z": [R_Z - NEMA_HALF, R_Z + NEMA_HALF]}},
            "Z": {"axis": "x", "perp_coord": Z_U, "z": Z_Z, "tip": Z_TIP, "points": "-X (left)", "coupler_range": list(Z_COUPLER), "face": Z_FACE, "plate_range": list(Z_PLATE_X), "body": {"x": list(Z_BODY_X), "y": [Z_U - NEMA_HALF, Z_U + NEMA_HALF], "z": [Z_Z - NEMA_HALF, Z_Z + NEMA_HALF]}},
        },
        "stage_holes": STAGE_HOLES,
        "light_center": LIGHT_CENTER,
        "light_d": LIGHT_D,
        "deck_bounds": [DECK_X0, DECK_Y0, DECK_X1, DECK_Y1],
        "deck_z": [DECK_Z0, DECK_Z1],
        "bench_z": BENCH_Z,
        "deck_top_above_bench": DECK_Z1 - BENCH_Z,
        "stage_top_range_above_bench": [DECK_Z1 - BENCH_Z + STAGE_HEIGHT_MIN, DECK_Z1 - BENCH_Z + STAGE_HEIGHT_MAX],
        "walls": {
            "left_x": list(LEFT_WALL_X), "right_x": list(RIGHT_WALL_X), "front_y": list(FRONT_WALL_Y),
            "side_tab_y": [list(t) for t in SIDE_TAB_Y], "front_tab_x": [list(t) for t in FRONT_TAB_X],
            "right_wall_notch": [list(RIGHT_WALL_NOTCH[0]), list(RIGHT_WALL_NOTCH[1])],
            "deck_x_notch": list(DECK_X_NOTCH),
        },
        "base_estimate": {"x": [BASE_X0, BASE_X1], "y": [BASE_Y0, BASE_Y1], "top_z": BASE_TOP_Z},
        "arm_box_estimate": list(ARM_BOX),
    }
    return parts, meta


# =================================================================== VALIDATION
def validate(parts, meta):
    rep = []
    ok = True

    def fail(msg):
        nonlocal ok
        ok = False
        rep.append("FAIL " + msg)

    by = {p.key: p for p in parts}
    for p in parts:
        if not p.poly.is_valid or p.poly.is_empty or p.poly.geom_type != "Polygon":
            fail(f"invalid polygon {p.key}: {p.poly.geom_type}")
        rep.append(f"{p.key}: {p.w:.2f} x {p.h:.2f} mm, area {p.poly.area:.0f} mm2, qty {p.qty}")

    deck = by["top_deck"].poly
    deck_rect = box(DECK_X0, DECK_Y0, DECK_X1, DECK_Y1)
    rep.append(f"Deck x[{DECK_X0}..{DECK_X1}] y[{DECK_Y0}..{DECK_Y1}] -> {DECK_X1-DECK_X0:.0f} x {DECK_Y1-DECK_Y0:.0f} mm")
    light = Point(*LIGHT_CENTER).buffer(LIGHT_D / 2.0)

    # ---- slot inventory (all must be cut from deck)
    slots = []
    for y0, y1 in SIDE_TAB_Y:
        slots.append(("sideL", box(LEFT_WALL_X[0], y0, LEFT_WALL_X[1], y1)))
        slots.append(("sideR", box(RIGHT_WALL_X[0], y0, RIGHT_WALL_X[1], y1)))
    for x0, x1 in FRONT_TAB_X:
        slots.append(("front", box(x0, FRONT_WALL_Y[0], x1, FRONT_WALL_Y[1])))
    for x0, x1 in Y_TABS:
        slots.append(("Y_tab", box(x0, Y_PLATE_Y[0], x1, Y_PLATE_Y[1])))
    for x0, x1 in R_TABS:
        slots.append(("R_tab", box(x0, R_PLATE_Y[0], x1, R_PLATE_Y[1])))
    for y0, y1 in Z_TABS:
        slots.append(("Z_tab", box(Z_PLATE_X[0], y0, Z_PLATE_X[1], y1)))
    nx0, nx1, ny0, ny1 = DECK_X_NOTCH
    slots.append(("X_notch", box(nx0, ny0, nx1, ny1)))

    for i, (n1, s1) in enumerate(slots):
        if s1.bounds[0] < DECK_X0 - 1e-6 or s1.bounds[1] < DECK_Y0 - 1e-6 or s1.bounds[2] > DECK_X1 + 1e-6 or s1.bounds[3] > DECK_Y1 + 1e-6:
            fail(f"slot {n1} outside deck")
        if n1 != "X_notch" and not deck_rect.buffer(1e-6).contains(s1):
            fail(f"slot {n1} not inside deck")
        if s1.distance(light) < 3.0:
            fail(f"slot {n1} too close to light hole")
        for px, py in STAGE_HOLES:
            if s1.distance(Point(px, py)) < 2.3 + 3.0:
                fail(f"slot {n1} too close to stage hole ({px},{py})")
        for n2, s2 in slots[i + 1:]:
            if s1.intersects(s2):
                fail(f"slot overlap {n1} vs {n2}")
            elif s1.distance(s2) < 3.0:
                fail(f"slots {n1}/{n2} too close ({s1.distance(s2):.2f} mm)")
        if not s1.is_valid:
            fail(f"slot {n1} invalid")
    for n, s in slots:
        core = s.buffer(-0.05)
        if not core.is_empty and deck.intersects(core):
            fail(f"slot {n} not cut out of deck")
    rep.append(f"{len(slots)} deck cut-outs (8 wall-tab slots, 6 plate-tab slots, 1 X notch) all separated >= 3 mm and clear of stage/light holes")
    for hx, hy in STAGE_HOLES:
        if not deck_rect.contains(Point(hx, hy)):
            fail(f"stage hole ({hx},{hy}) outside deck")
        if Point(hx, hy).distance(light) < 5.0:
            fail(f"stage hole ({hx},{hy}) too close to light hole")
        if deck.covers(Point(hx, hy)):
            fail(f"stage hole ({hx},{hy}) not cut")
    if deck.covers(Point(*LIGHT_CENTER)):
        fail("light hole not cut")
    # X notch reaches right edge (open notch)
    if abs(nx1 - DECK_X1) > 1e-6:
        fail("X notch does not reach deck right edge")
    rep.append(f"X notch x[{nx0}..{nx1}] y[{ny0}..{ny1}] open to right edge; clears X plate (x {X_PLATE_X[0]:.1f}..{X_PLATE_X[1]:.1f}, y {X_PANEL_Y[0]}..{X_PANEL_Y[1]}) by 0.5 mm in y")

    # ---- wall checks
    lw, rw, fw = by["side_wall_left"].poly, by["side_wall_right"].poly, by["front_wall"].poly
    if lw.bounds != (DECK_Y0, BENCH_Z, DECK_Y1, DECK_Z1):
        fail(f"left wall bounds unexpected {lw.bounds}")
    if fw.bounds != (LEFT_WALL_X[1], BENCH_Z, RIGHT_WALL_X[0], DECK_Z1):
        fail(f"front wall bounds unexpected {fw.bounds}")
    (ry0, ry1), (rz0, rz1) = RIGHT_WALL_NOTCH
    notch_box = box(ry0, rz0, ry1, rz1)
    if rw.intersection(notch_box).area > 1e-6:
        fail("right wall notch not cut")
    rep.append(f"Right wall notch y[{ry0}..{ry1}] z[{rz0}..{rz1}] cut; right wall bounds {tuple(round(v,1) for v in rw.bounds)}")
    rep.append(f"Base x[{BASE_X0}..{BASE_X1}] y[{BASE_Y0}..{BASE_Y1}] top z={BASE_TOP_Z}: wall gaps left {BASE_X0-LEFT_WALL_X[1]:.1f} mm, right {RIGHT_WALL_X[0]-BASE_X1:.1f} mm; front wall y[{FRONT_WALL_Y[0]}..{FRONT_WALL_Y[1]}] is {BASE_Y0-FRONT_WALL_Y[1]:.1f} mm ahead of base front")
    if LEFT_WALL_X[1] >= BASE_X0 or RIGHT_WALL_X[0] <= BASE_X1:
        fail("side wall overlaps base footprint")
    if FRONT_WALL_Y[1] >= BASE_Y0:
        fail("front wall overlaps base footprint")

    # ---- plate hole checks
    def hole_ok(poly, hu, hz, margin=3.0):
        P = Point(hu, hz)
        if poly.covers(P):
            return False
        return Polygon(poly.exterior).exterior.distance(P) >= margin

    plates = {
        "motor_plate_X": (by["motor_plate_X"].poly, X_U, X_Z),
        "motor_plate_Y": (by["motor_plate_Y"].poly, Y_U, Y_Z),
        "motor_plate_R": (by["motor_plate_R"].poly, R_U, R_Z),
        "motor_plate_Z": (by["motor_plate_Z"].poly, Z_U, Z_Z),
    }
    for key, (poly, cu, cz) in plates.items():
        if poly.covers(Point(cu, cz)):
            fail(f"{key} boss hole not cut")
        for hu, hz in nema_holes(cu, cz):
            if not hole_ok(poly, hu, hz, 3.0):
                fail(f"{key} NEMA hole ({hu:.2f},{hz:.2f}) not properly inside plate")
        rep.append(f"{key}: axis ({cu:.2f},{cz:.2f}); NEMA holes u {cu-NEMA_HOLE:.2f}/{cu+NEMA_HOLE:.2f} z {cz-NEMA_HOLE:.2f}/{cz+NEMA_HOLE:.2f}")

    # tab continuity: tabs connect panel to deck
    tabcheck = [
        ("motor_plate_Y", Y_TABS, "x"), ("motor_plate_R", R_TABS, "x"), ("motor_plate_Z", Z_TABS, "y"),
    ]
    for key, tabs, axisname in tabcheck:
        poly = by[key].poly
        for a0, a1 in tabs:
            # tab footprint in deck plane must be part of plate poly at z -4.5 and continuous into panel
            mid = (a0 + a1) / 2
            seg = poly.intersection(box(mid - 0.05, DECK_Z0 + 0.2, mid + 0.05, 200)) if axisname == "x" else None
            # simpler: check vertical strip at mid spans deck top continuously
            if axisname == "x":
                strip = poly.intersection(box(mid - 0.05, DECK_Z0, mid + 0.05, 40))
                sec = poly.intersection(box(mid - 0.05, 0.2, mid + 0.05, 200))
            else:
                strip = poly.intersection(box(mid - 0.05, DECK_Z0, mid + 0.05, 40))
                sec = poly.intersection(box(mid - 0.05, 0.2, mid + 0.05, 200))
            if strip.is_empty or sec.is_empty:
                fail(f"{key} tab at {axisname}={a0}..{a1} not continuous through deck")
            rep.append(f"  {key} tab {axisname}[{a0}..{a1}] spans z {strip.bounds[1]:.1f}..{strip.bounds[3]:.1f}")

    # ---- motor clearances (stage frame; deck top z=0, bench z=-55, base top z=-20)
    def chk_motor(name, body, min_clear_deck=None, desc=""):
        (x0, x1), (y0, y1), (z0, z1) = body["x"], body["y"], body["z"]
        rep.append(f"Motor {name} body x[{x0:.2f},{x1:.2f}] y[{y0:.2f},{y1:.2f}] z[{z0:.2f},{z1:.2f}] = {z0-BENCH_Z:.2f}..{z1-BENCH_Z:.2f} mm above bench; {z0:.2f} mm rel deck top{('; ' + desc) if desc else ''}")
        if z0 < BENCH_Z + 2.0:
            fail(f"motor {name} too low above bench")
        return z0

    mx = meta["knobs"]["X"]["body"]
    my = meta["knobs"]["Y"]["body"]
    mr = meta["knobs"]["R"]["body"]
    mz = meta["knobs"]["Z"]["body"]
    zx = chk_motor("X", mx, desc="crosses deck/wall plane; deck notch + right-wall notch relief")
    zy = chk_motor("Y", my, desc="entirely in front of base (y < -60)")
    zr = chk_motor("R", mr, desc="entirely in front of base")
    zz = chk_motor("Z", mz, desc="outside base left edge x=-110 by 8.1 mm")
    # X motor above base top
    if zx < BASE_TOP_Z + 1.0:
        fail("X motor below base top estimate")
    if my["y"][1] > BASE_Y0:
        fail("Y motor overlaps base depth")
    if mr["y"][1] > BASE_Y0:
        fail("R motor overlaps base depth")
    if mz["x"][1] > BASE_X0:
        fail("Z motor overlaps base footprint in X")
    # motor-motor gaps (z separation on shared sides)
    gap_yr = mr["z"][0] - my["z"][1]
    gap_xr = mr["z"][0] - mx["z"][1]
    rep.append(f"Motor clearances: Y-R vertical gap {gap_yr:.2f} mm; X-R vertical gap {gap_xr:.2f} mm; X on right, Z on left, Y+R front, back empty")
    if gap_yr < 2.0:
        fail("Y/R motors too close")
    if gap_xr < 2.0:
        fail("X/R motors too close")
    # X motor vs right wall notch coverage
    if not (ry0 <= mx["y"][0] and mx["y"][1] <= ry1):
        fail("right wall notch does not cover X motor y span")
    if rz0 > mx["z"][0] - 0.5:
        fail(f"right wall notch not deep enough: notch bottom z={rz0}, X motor bottom z={mx['z'][0]:.2f}")
    rep.append(f"X motor vs right wall: notch y[{ry0}..{ry1}] covers body y[{mx['y'][0]:.2f}..{mx['y'][1]:.2f}] (margin {min(mx['y'][0]-ry0, ry1-mx['y'][1]):.2f} mm); notch bottom z={rz0} vs motor bottom {mx['z'][0]:.2f} -> {mx['z'][0]-rz0:.2f} mm clear")
    # X motor vs deck notch
    if not (nx0 <= X_PLATE_X[0] and X_PLATE_X[1] <= nx1 and ny0 <= X_PANEL_Y[0] and X_PANEL_Y[1] <= ny1):
        fail("deck notch does not cover plate X")
    if not (nx0 <= mx["x"][0] and ny0 <= mx["y"][0] and mx["y"][1] <= ny1):
        fail("deck notch does not cover X motor footprint")
    rep.append(f"X plate z[{X_PANEL_Z[0]}..{X_PANEL_Z[1]}] passes through deck notch; bottom z={X_PANEL_Z[0]} (bench {X_PANEL_Z[0]-BENCH_Z:.1f} mm) clears base top {BASE_TOP_Z} by {X_PANEL_Z[0]-BASE_TOP_Z:.1f} mm")
    # plate Y/R/Z x/y bounds & deck coverage
    for key, lo, hi in [("motor_plate_Y", Y_PLATE_Y[0], Y_PLATE_Y[1]), ("motor_plate_R", R_PLATE_Y[0], R_PLATE_Y[1])]:
        if lo - 0.0 < DECK_Y0 or hi > DECK_Y1:
            fail(f"{key} outside deck y range")
    if Z_PLATE_X[0] < DECK_X0 or Z_PLATE_X[1] > DECK_X1:
        fail("plate Z outside deck x range")
    if Y_PLATE_Y[0] < FRONT_WALL_Y[1]:
        fail("plate Y hit front wall")
    if Z_PLATE_X[0] - LEFT_WALL_X[1] < 2.0:
        fail("plate Z too close to left wall")
    rep.append(f"Plate Z x[{Z_PLATE_X[0]:.2f}..{Z_PLATE_X[1]:.2f}] vs left wall inner face {LEFT_WALL_X[1]}: {Z_PLATE_X[0]-LEFT_WALL_X[1]:.2f} mm; plate Y face {Y_PLATE_Y[0]} vs front wall rear face {FRONT_WALL_Y[1]}: {Y_PLATE_Y[0]-FRONT_WALL_Y[1]:.2f} mm")
    # couplers above deck
    for nm, rng, zc in [("X", X_COUPLER, X_Z), ("Y", Y_COUPLER, Y_Z), ("R", R_COUPLER, R_Z), ("Z", Z_COUPLER, Z_Z)]:
        low = zc - COUPLER_R
        rep.append(f"Coupler {nm}: range {rng[0]:.1f}..{rng[1]:.1f} len {rng[1]-rng[0]:.1f}, lowest z={low:.2f} ({low:.2f} mm above deck top)")
        if low <= 0.5:
            fail(f"coupler {nm} too close to deck")
    # heights summary
    rep.append(f"Deck top = {DECK_Z1-BENCH_Z:.1f} mm above bench; deck underside = {DECK_Z0-BENCH_Z:.1f} mm; base top estimate {BASE_TOP_ABOVE_BENCH:.0f} mm -> {BASE_TOP_ABOVE_BENCH-(DECK_Z0-BENCH_Z):.1f} mm gap under deck")
    rep.append(f"LT60-LM table top = {DECK_Z1-BENCH_Z+STAGE_HEIGHT_MIN:.0f}..{DECK_Z1-BENCH_Z+STAGE_HEIGHT_MAX:.0f} mm above bench (focus estimate ~140 mm)")
    rep.append(f"X motor bottom {zx:.2f} rel deck = {zx-BENCH_Z:.2f} mm above bench vs base top {BASE_TOP_ABOVE_BENCH:.0f} mm -> clears by {zx-BASE_TOP_Z:.2f} mm")
    rep.append("ALL CHECKS PASSED" if ok else "VALIDATION FAILED")
    return ok, rep


# =================================================================== DXF utils
def poly_to_dxf(msp, poly, dx=0.0, dy=0.0, layer="CUT"):
    def ring(coords):
        pts = [(x + dx, y + dy) for x, y in coords]
        if pts[0] == pts[-1]:
            pts = pts[:-1]
        msp.add_lwpolyline(pts, close=True, dxfattribs={"layer": layer})
    ring(poly.exterior.coords)
    for interior in poly.interiors:
        ring(interior.coords)


def write_dxf(path, polys, labels=None, border=None):
    doc = ezdxf.new("R2010", setup=True)
    doc.header["$INSUNITS"] = 4
    doc.header["$MEASUREMENT"] = 1
    msp = doc.modelspace()
    for poly, dx, dy in polys:
        poly_to_dxf(msp, poly, dx, dy)
    if border:
        x0, y0, x1, y1 = border
        msp.add_lwpolyline([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], close=True, dxfattribs={"layer": "NOTES"})
    if labels:
        for t, x, y, h in labels:
            msp.add_text(t, height=h, dxfattribs={"layer": "NOTES"}).set_placement((x, y), align=TextEntityAlignment.BOTTOM_LEFT)
    doc.saveas(path)


def pack_parts(parts, sheet_w=600.0, sheet_h=400.0, margin=8.0, gap=7.0):
    items = []
    for p in parts:
        for q in range(p.qty):
            items.append((p, q))
    order = sorted(items, key=lambda it: -(it[0].w * it[0].h))
    placed = []
    x = margin; y = margin; row_h = 0.0
    for p, q in order:
        w, h = p.w, p.h
        if x + w > sheet_w - margin + 1e-6:
            x = margin; y += row_h + gap; row_h = 0.0
        if y + h > sheet_h - margin + 1e-6:
            return None
        bx0, by0, _, _ = p.poly.bounds
        placed.append((p, q, x - bx0, y - by0))
        x += w + gap; row_h = max(row_h, h)
    return placed


SHEET_CANDIDATES = [(600, 400), (700, 400), (800, 400), (800, 500)]


def choose_sheet(parts):
    for sw, sh in SHEET_CANDIDATES:
        placed = pack_parts(parts, sheet_w=sw, sheet_h=sh)
        if placed is not None:
            return float(sw), float(sh), placed
    raise SystemExit("Could not pack sheet")


def main():
    parts, meta = build_parts()
    ok, report = validate(parts, meta)
    print("\n".join(report))
    if not ok:
        raise SystemExit("Validation failed; not writing production files")

    for fn in os.listdir(DXF_DIR):
        if fn.lower().endswith(".dxf"):
            os.remove(os.path.join(DXF_DIR, fn))

    manifest = []
    for p in parts:
        poly0 = affinity.translate(p.poly, xoff=-p.poly.bounds[0], yoff=-p.poly.bounds[1])
        write_dxf(os.path.join(DXF_DIR, f"{p.key}.dxf"), [(poly0, 0.0, 0.0)])
        manifest.append({
            "key": p.key, "name": p.name, "qty": p.qty, "material": p.material,
            "thickness_mm": p.thickness, "width_mm": round(p.w, 2), "height_mm": round(p.h, 2),
            "plane": p.plane, "dxf": f"dxf/{p.key}.dxf", "notes": p.notes,
            "area_mm2": round(p.poly.area, 1),
        })

    sheet_w, sheet_h, placed = choose_sheet(parts)
    sheet_polys = []
    labels = []
    for p, q, dx, dy in placed:
        sheet_polys.append((p.poly, dx, dy))
        b = p.poly.bounds
        labels.append((f"{p.key} #{q+1}", b[0] + dx + 2.0, b[3] + dy + 2.0, 3.5))
    write_dxf(os.path.join(DXF_DIR, "MDF5_CutSheet_ALL.dxf"), sheet_polys, labels, border=(0, 0, sheet_w, sheet_h))

    out = {
        "units": "mm", "material": "MDF 5 mm", "sheet_size_mm": [sheet_w, sheet_h],
        "revision": meta.get("revision"),
        "parts": manifest, "meta": meta, "validation": report,
    }
    with open(os.path.join(HERE, "source", "build.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("Wrote", len(manifest), "part DXFs + combined sheet", sheet_w, "x", sheet_h, "| total pieces", sum(p.qty for p in parts))


if __name__ == "__main__":
    main()
