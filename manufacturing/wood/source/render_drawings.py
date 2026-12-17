"""Render manufacturer package (PDF) + preview PNGs from the same geometry as the DXFs (Rev. D)."""
import os
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon as MplPolygon
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np

import generate_wood as gw

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # manufacturing/wood
PREV = os.path.join(os.path.dirname(HERE), "preview")
DRAW = os.path.join(HERE, "drawings")
os.makedirs(PREV, exist_ok=True)
os.makedirs(DRAW, exist_ok=True)

PARTS, META = gw.build_parts()
PARTS_BY_KEY = {p.key: p for p in PARTS}
SW, SH, PLACED = gw.choose_sheet(PARTS)

COLORS = {
    "top_deck": "#e6c983", "side_wall_left": "#c8a258", "side_wall_right": "#c8a258",
    "front_wall": "#b08a44", "motor_plate_X": "#b9c7d6", "motor_plate_Y": "#aebfd0",
    "motor_plate_R": "#c2cedb", "motor_plate_Z": "#aebfd0",
}
MOTOR_COL = {"X": "#16a085", "Y": "#2980b9", "R": "#8e44ad", "Z": "#d35400"}
CPL_COL = "#95a5a6"
KNOB_COL = "#e67e22"


def draw_poly(ax, poly, dx=0.0, dy=0.0, face="#d8b56a", edge="#333333", lw=1.0, alpha=1.0, zorder=1, ls="-"):
    ext = [(x + dx, y + dy) for x, y in poly.exterior.coords]
    ax.add_patch(MplPolygon(ext, closed=True, facecolor=face, edgecolor=edge, lw=lw, alpha=alpha, zorder=zorder, linestyle=ls))
    for ring in poly.interiors:
        pts = [(x + dx, y + dy) for x, y in ring.coords]
        ax.add_patch(MplPolygon(pts, closed=True, facecolor="#f8f6f0", edgecolor=edge, lw=lw * 0.8, zorder=zorder + 1, linestyle=ls))


# ------------------------------------------------------------------ TOP VIEW
def plot_top(ax, show_dims=True):
    draw_poly(ax, PARTS_BY_KEY["top_deck"].poly, face="#f0dca8", lw=1.3, zorder=2)
    # estimated microscope base outline
    ax.add_patch(Rectangle((gw.BASE_X0, gw.BASE_Y0), gw.BASE_X1 - gw.BASE_X0, gw.BASE_Y1 - gw.BASE_Y0,
                           fill=False, ls=(0, (6, 3)), ec="#2e86c1", lw=1.2, zorder=3))
    ax.text(gw.BASE_X0 + 3, gw.BASE_Y1 - 4, "microscope base 220 x 140 (estimated; y -60..+80)\narm/back exit the open back (+Y) - deck stops at y=+42",
            fontsize=6.6, color="#2e86c1", va="top", zorder=11)
    # arm keep-out (estimated)
    ax.add_patch(Rectangle((gw.ARM_BOX[0], gw.ARM_BOX[2]), gw.ARM_BOX[1] - gw.ARM_BOX[0], gw.ARM_BOX[3] - gw.ARM_BOX[2],
                           fill=False, ls=(0, (2, 2)), ec="#7f8c8d", lw=0.9, zorder=3))
    ax.text(gw.ARM_BOX[0] + 2, gw.ARM_BOX[2] + 3, "arm keep-out (est.)", fontsize=6.0, color="#7f8c8d", zorder=11)
    # wall footprints (dashed)
    for x0, x1 in (gw.LEFT_WALL_X, gw.RIGHT_WALL_X):
        ax.add_patch(Rectangle((x0, gw.DECK_Y0), x1 - x0, gw.DECK_Y1 - gw.DECK_Y0, fill=False, ec="#7a5b1e", lw=0.9, ls="--", zorder=4))
    ax.add_patch(Rectangle((gw.LEFT_WALL_X[1], gw.FRONT_WALL_Y[0]), gw.RIGHT_WALL_X[0] - gw.LEFT_WALL_X[1], gw.FRONT_WALL_Y[1] - gw.FRONT_WALL_Y[0],
                           fill=False, ec="#7a5b1e", lw=0.9, ls="--", zorder=4))
    # plates in plan (thin strips)
    ax.add_patch(Rectangle((gw.X_PLATE_X[0], gw.X_PANEL_Y[0]), gw.MDF_T, gw.X_PANEL_Y[1] - gw.X_PANEL_Y[0], facecolor=COLORS["motor_plate_X"], edgecolor="#333", lw=0.8, zorder=5))
    ax.add_patch(Rectangle((gw.Y_PANEL_X[0], gw.Y_PLATE_Y[0]), gw.Y_PANEL_X[1] - gw.Y_PANEL_X[0], gw.MDF_T, facecolor=COLORS["motor_plate_Y"], edgecolor="#333", lw=0.8, zorder=5))
    ax.add_patch(Rectangle((gw.R_PANEL_X[0], gw.R_PLATE_Y[0]), gw.R_PANEL_X[1] - gw.R_PANEL_X[0], gw.MDF_T, facecolor=COLORS["motor_plate_R"], edgecolor="#333", lw=0.8, zorder=5))
    ax.add_patch(Rectangle((gw.Z_PLATE_X[0], gw.Z_PANEL_Y[0]), gw.MDF_T, gw.Z_PANEL_Y[1] - gw.Z_PANEL_Y[0], facecolor=COLORS["motor_plate_Z"], edgecolor="#333", lw=0.8, zorder=5))
    # couplers (top footprint 18 wide, length 31.6)
    ax.add_patch(Rectangle((gw.X_COUPLER[0], gw.X_U - 9), gw.X_COUPLER[1] - gw.X_COUPLER[0], 18, facecolor=KNOB_COL, edgecolor="#2c3e50", lw=0.9, alpha=0.9, zorder=6))
    ax.add_patch(Rectangle((gw.Y_U - 9, gw.Y_COUPLER[0]), 18, gw.Y_COUPLER[1] - gw.Y_COUPLER[0], facecolor=KNOB_COL, edgecolor="#2c3e50", lw=0.9, alpha=0.9, zorder=6))
    ax.add_patch(Rectangle((gw.R_U - 9, gw.R_COUPLER[0]), 18, gw.R_COUPLER[1] - gw.R_COUPLER[0], facecolor=KNOB_COL, edgecolor="#2c3e50", lw=0.9, alpha=0.9, zorder=6))
    ax.add_patch(Rectangle((gw.Z_COUPLER[0], gw.Z_U - 9), gw.Z_COUPLER[1] - gw.Z_COUPLER[0], 18, facecolor=KNOB_COL, edgecolor="#2c3e50", lw=0.9, alpha=0.9, zorder=6))
    # motors footprints
    for nm, body, col in (("X", META["knobs"]["X"]["body"], MOTOR_COL["X"]),
                          ("Y", META["knobs"]["Y"]["body"], MOTOR_COL["Y"]),
                          ("R", META["knobs"]["R"]["body"], MOTOR_COL["R"]),
                          ("Z", META["knobs"]["Z"]["body"], MOTOR_COL["Z"])):
        x0, x1 = body["x"]; y0, y1 = body["y"]
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, facecolor=col, edgecolor="#1b2631", lw=1.0, alpha=0.72, zorder=7))
        ax.text((x0 + x1) / 2, (y0 + y1) / 2, f"NEMA 17 {nm}", ha="center", va="center", fontsize=6.6, color="white", weight="bold", zorder=8)
    # stage base 60x60 + table Ø60 + holes
    ax.add_patch(Rectangle((-30, -30), 60, 60, fill=False, ec="#c0392b", lw=1.4, zorder=9))
    ax.add_patch(Circle(gw.LIGHT_CENTER, gw.LIGHT_D / 2, fill=False, ec="#2e86c1", lw=1.0, ls=":", zorder=9))
    ax.add_patch(Circle((0, 0), 30, fill=False, ec="#c0392b", lw=0.8, ls="--", zorder=9))
    ax.text(0, 0, "O52 light hole\nLT60 table centre (0,0)", ha="center", va="center", fontsize=6.4, color="#922b21", zorder=11)
    for hx, hy in META["stage_holes"]:
        ax.add_patch(Circle((hx, hy), 2.3, facecolor="none", edgecolor="#7f8c8d", lw=0.9, zorder=10))
        ax.plot([hx - 2.8, hx + 2.8], [hy, hy], color="#7f8c8d", lw=0.7, zorder=10)
        ax.plot([hx, hx], [hy - 2.8, hy + 2.8], color="#7f8c8d", lw=0.7, zorder=10)
    # labels
    ax.text((gw.X_COUPLER[0] + gw.X_COUPLER[1]) / 2, gw.X_U, "X", fontsize=7.5, weight="bold", color="white", ha="center", va="center", zorder=10)
    ax.text(gw.Y_U, (gw.Y_COUPLER[0] + gw.Y_COUPLER[1]) / 2, "Y", fontsize=7.5, weight="bold", color="white", ha="center", va="center", zorder=10)
    ax.text(gw.R_U, (gw.R_COUPLER[0] + gw.R_COUPLER[1]) / 2, "R", fontsize=7.5, weight="bold", color="white", ha="center", va="center", zorder=10)
    ax.text((gw.Z_COUPLER[0] + gw.Z_COUPLER[1]) / 2, gw.Z_U, "Z", fontsize=7.5, weight="bold", color="white", ha="center", va="center", zorder=10)
    ax.set_xlim(-168, 165)
    ax.set_ylim(-152, 92)
    ax.set_aspect("equal")
    ax.grid(True, color="#e6e6e6", lw=0.5, zorder=0)
    ax.set_xlabel("X (mm)"); ax.set_ylabel("Y (mm)")
    ax.set_title("TOP VIEW - Rev. D (X right · Y front · Z left · R front; all unrolled)", fontsize=8.2, weight="bold")
    if show_dims:
        ax.annotate("", xy=(gw.DECK_X0, -145), xytext=(gw.DECK_X1, -145), arrowprops=dict(arrowstyle="<->", color="#333", lw=0.9))
        ax.text((gw.DECK_X0 + gw.DECK_X1) / 2, -142, "245 mm deck (x -128..117)", ha="center", va="bottom", fontsize=7)
        ax.annotate("", xy=(152, gw.DECK_Y0), xytext=(152, gw.DECK_Y1), arrowprops=dict(arrowstyle="<->", color="#333", lw=0.9))
        ax.text(154, (gw.DECK_Y0 + gw.DECK_Y1) / 2, "154 mm", ha="left", va="center", rotation=90, fontsize=7)
        ax.annotate("deck notch for plate X + low X motor\n(x 92..117, y -70.5..-13.5)", xy=(104.6, -42), xytext=(120, -118), fontsize=6.4, color="#2c3e50",
                    arrowprops=dict(arrowstyle="->", color="#2c3e50", lw=0.8))
        ax.annotate("plate Z (x -118.1..-113.1)\nZ knob LEFT (h 41.5)", xy=(-115.6, 12), xytext=(-160, 55), fontsize=6.4, color="#1b4f72",
                    arrowprops=dict(arrowstyle="->", color="#1b4f72", lw=0.8))
        ax.annotate("plate R (y -86.3..-81.3)\nR knob FRONT (h 70.05)", xy=(gw.R_U, -83.8), xytext=(-70, -135), fontsize=6.4, color="#6c3483",
                    arrowprops=dict(arrowstyle="->", color="#6c3483", lw=0.8))
        ax.annotate("plate Y (y -104.6..-99.6)\nY knob FRONT (h 23)", xy=(-42, -102.1), xytext=(-2, -128), fontsize=6.4, color="#1f618d",
                    arrowprops=dict(arrowstyle="->", color="#1f618d", lw=0.8))
        ax.text(-124, 36, "open back (+Y)\n(no wall)", fontsize=6.4, color="#7a5b1e", ha="left", va="top")


# ------------------------------------------------------------------ FRONT ELEVATION (XZ)
def plot_front(ax, show_dims=True):
    ax.add_patch(Rectangle((gw.BASE_X0, gw.BENCH_Z), gw.BASE_X1 - gw.BASE_X0, gw.BASE_TOP_Z - gw.BENCH_Z,
                           facecolor="#aed6f1", edgecolor="#2e86c1", lw=1.0, alpha=0.30, ls="--", zorder=1))
    ax.text(0, gw.BENCH_Z + 8, "estimated microscope base 220 wide, top 35 mm above bench", ha="center", fontsize=6.5, color="#21618c")
    # walls (seen edge-on: left/right walls are the XZ silhouettes)
    ax.add_patch(Rectangle((gw.LEFT_WALL_X[0], gw.BENCH_Z), 5, 50, facecolor="#c8a258", edgecolor="#333", lw=0.9, zorder=3))
    ax.add_patch(Rectangle((gw.RIGHT_WALL_X[0], gw.BENCH_Z), 5, 50, facecolor="#c8a258", edgecolor="#333", lw=0.9, zorder=3))
    # right wall notch is below; dashed outline shows notch zone in front projection
    (ry0, ry1), (rz0, rz1) = gw.RIGHT_WALL_NOTCH
    ax.add_patch(Rectangle((gw.RIGHT_WALL_X[0], rz0), 5, rz1 - rz0, facecolor="white", edgecolor="#a04000", lw=0.8, ls=":", zorder=4))
    ax.text(gw.RIGHT_WALL_X[0] + 2.5, rz0 - 2.5, "notch in wall", ha="center", va="top", fontsize=5.7, color="#a04000", rotation=90)
    # front wall seen as thin strip at bench (y -112..-107)
    ax.add_patch(Rectangle((gw.LEFT_WALL_X[1], gw.BENCH_Z), gw.RIGHT_WALL_X[0] - gw.LEFT_WALL_X[1], 50, fill=False, ec="#7a5b1e", lw=0.7, ls=":", zorder=2))
    # deck
    ax.add_patch(Rectangle((gw.DECK_X0, gw.DECK_Z0), gw.DECK_X1 - gw.DECK_X0, gw.MDF_T, facecolor="#e6c983", edgecolor="#333", lw=1.0, zorder=4))
    # notch in deck (open right edge, x 92..117): show opening
    ax.add_patch(Rectangle((gw.DECK_X_NOTCH[0], gw.DECK_Z0), gw.DECK_X_NOTCH[1] - gw.DECK_X_NOTCH[0], gw.MDF_T, facecolor="white", edgecolor="#333", lw=0.7, ls=":", zorder=5))
    # stage box (60 wide, 80 tall at modeled Z, up to 90)
    ax.add_patch(Rectangle((-30, 0), 60, gw.STAGE_HEIGHT_MIN, facecolor="#e74c3c", alpha=0.15, edgecolor="#c0392b", lw=1.2, zorder=5))
    ax.add_patch(Rectangle((-30, gw.STAGE_HEIGHT_MIN), 60, gw.STAGE_HEIGHT_MAX - gw.STAGE_HEIGHT_MIN, facecolor="none", edgecolor="#c0392b", lw=0.8, ls="--", zorder=5))
    ax.text(0, 42, "LT60-LM\n60 x 60\nh 80-90", ha="center", va="center", fontsize=6.8, color="#c0392b", zorder=6)
    # plates edge-on (X, Z) and face-on (Y, R)
    ax.add_patch(Rectangle((gw.X_PLATE_X[0], gw.X_PANEL_Z[0]), 5, gw.X_PANEL_Z[1] - gw.X_PANEL_Z[0], facecolor=COLORS["motor_plate_X"], edgecolor="#333", lw=0.9, alpha=0.95, zorder=5))
    ax.add_patch(Rectangle((gw.Z_PLATE_X[0], gw.Z_PANEL_Z[0]), 5, gw.Z_PANEL_Z[1] - gw.Z_PANEL_Z[0], facecolor=COLORS["motor_plate_Z"], edgecolor="#333", lw=0.9, alpha=0.95, zorder=5))
    for key, col in (("motor_plate_Y", COLORS["motor_plate_Y"]), ("motor_plate_R", COLORS["motor_plate_R"])):
        draw_poly(ax, PARTS_BY_KEY[key].poly, face=col, edge="#333", lw=0.8, alpha=0.75, zorder=4)
    # couplers: X and Z side-view rectangles; Y and R end-on circles
    ax.add_patch(Rectangle((gw.X_COUPLER[0], gw.X_Z - 9), gw.X_COUPLER[1] - gw.X_COUPLER[0], 18, facecolor=KNOB_COL, edgecolor="#2c3e50", lw=0.9, alpha=0.9, zorder=6))
    ax.add_patch(Rectangle((gw.Z_COUPLER[0], gw.Z_Z - 9), gw.Z_COUPLER[1] - gw.Z_COUPLER[0], 18, facecolor=KNOB_COL, edgecolor="#2c3e50", lw=0.9, alpha=0.9, zorder=6))
    for nm, pt, col in (("X", (gw.X_U, gw.X_Z), gw.X_Z), ("Z", (gw.Z_U, gw.Z_Z), gw.Z_Z), ("Y", (gw.Y_U, gw.Y_Z), gw.Y_Z), ("R", (gw.R_U, gw.R_Z), gw.R_Z)):
        if nm in ("Y", "R"):
            ax.add_patch(Circle(pt, 9, fill=False, ec=KNOB_COL, lw=1.0, zorder=6))
    # motors: X, Z side view rectangles; Y, R end-on squares
    bx = META["knobs"]["X"]["body"]; bz = META["knobs"]["Z"]["body"]; by = META["knobs"]["Y"]["body"]; br = META["knobs"]["R"]["body"]
    ax.add_patch(Rectangle((bx["x"][0], bx["z"][0]), bx["x"][1] - bx["x"][0], bx["z"][1] - bx["z"][0], facecolor=MOTOR_COL["X"], edgecolor="#1b2631", lw=1.0, alpha=0.72, zorder=8))
    ax.add_patch(Rectangle((bz["x"][0], bz["z"][0]), bz["x"][1] - bz["x"][0], bz["z"][1] - bz["z"][0], facecolor=MOTOR_COL["Z"], edgecolor="#1b2631", lw=1.0, alpha=0.72, zorder=8))
    ax.add_patch(Rectangle((by["x"][0], by["z"][0]), by["x"][1] - by["x"][0], by["z"][1] - by["z"][0], facecolor=MOTOR_COL["Y"], edgecolor="#1b2631", lw=1.0, alpha=0.72, zorder=8))
    ax.add_patch(Rectangle((br["x"][0], br["z"][0]), br["x"][1] - br["x"][0], br["z"][1] - br["z"][0], facecolor=MOTOR_COL["R"], edgecolor="#1b2631", lw=1.0, alpha=0.72, zorder=8))
    ax.text((bx["x"][0] + bx["x"][1]) / 2, (bx["z"][0] + bx["z"][1]) / 2, "X motor\nx 104.6..145.1\nlowest 44.85", ha="center", va="center", fontsize=6.0, color="white", weight="bold", zorder=9)
    ax.text((bz["x"][0] + bz["x"][1]) / 2, (bz["z"][0] + bz["z"][1]) / 2, "Z motor (LEFT)\nx -158.6..-118.1", ha="center", va="center", fontsize=6.0, color="white", weight="bold", zorder=9)
    ax.text((by["x"][0] + by["x"][1]) / 2, (by["z"][0] + by["z"][1]) / 2, "Y", ha="center", va="center", fontsize=7.5, color="white", weight="bold", zorder=9)
    ax.text((br["x"][0] + br["x"][1]) / 2, (br["z"][0] + br["z"][1]) / 2, "R", ha="center", va="center", fontsize=7.5, color="white", weight="bold", zorder=9)
    ax.axhline(0, color="#666", lw=0.6); ax.axhline(gw.BENCH_Z, color="#666", lw=0.6)
    ax.text(-166, gw.BENCH_Z + 2, "bench z=-55", fontsize=6, color="#555")
    ax.text(-166, 2, "deck top z=0 (55 above bench)", fontsize=6, color="#555")
    ax.set_xlim(-170, 152); ax.set_ylim(-64, 108)
    ax.set_aspect("equal"); ax.grid(True, color="#ececec", lw=0.5, zorder=0)
    ax.set_xlabel("X (mm)"); ax.set_ylabel("Z (mm, 0 = deck top)")
    ax.set_title("FRONT ELEVATION (from -Y) - X right-low, Z left-high, Y+R front", fontsize=8.2, weight="bold")
    if show_dims:
        ax.annotate("", xy=(-158.6, -58), xytext=(-118.1, -58), arrowprops=dict(arrowstyle="<->", color="#333", lw=0.9))
        ax.text(-138.35, -56, "Z motor 40.5", ha="center", va="bottom", fontsize=6.2)
        ax.annotate("", xy=(104.6, -58), xytext=(145.1, -58), arrowprops=dict(arrowstyle="<->", color="#333", lw=0.9))
        ax.text(124.85, -56, "X motor 40.5", ha="center", va="bottom", fontsize=6.2)
        ax.annotate("X motor bottom 44.85 mm above bench\n= 9.85 mm above 35 mm base-top estimate", xy=(120, -10.15), xytext=(18, -36), fontsize=6.2, color="#0e6655",
                    arrowprops=dict(arrowstyle="->", color="#0e6655", lw=0.8))
        ax.annotate("Y motor above deck top (z 1.85)", xy=(-42, 1.85), xytext=(-90, 52), fontsize=6.2, color="#1f618d",
                    arrowprops=dict(arrowstyle="->", color="#1f618d", lw=0.8))


# ------------------------------------------------------------------ RIGHT ELEVATION (YZ)
def plot_right(ax, show_dims=True):
    ax.add_patch(Rectangle((gw.BASE_Y0, gw.BENCH_Z), gw.BASE_Y1 - gw.BASE_Y0, gw.BASE_TOP_Z - gw.BENCH_Z,
                           facecolor="#aed6f1", edgecolor="#2e86c1", lw=1.0, alpha=0.30, ls="--", zorder=1))
    ax.text(10, gw.BENCH_Z + 8, "estimated microscope base 140 deep (y -60..+80)", ha="center", fontsize=6.4, color="#21618c")
    # side wall (right wall face, with notch cut in top edge)
    draw_poly(ax, PARTS_BY_KEY["side_wall_right"].poly, face="#c8a258", edge="#333", lw=0.9, alpha=0.85, zorder=3)
    # front wall (seen edge-on as thin strip)
    ax.add_patch(Rectangle((gw.FRONT_WALL_Y[0], gw.BENCH_Z), 5, 50, facecolor="#b08a44", edgecolor="#333", lw=0.9, zorder=3))
    # deck
    ax.add_patch(Rectangle((gw.DECK_Y0, gw.DECK_Z0), gw.DECK_Y1 - gw.DECK_Y0, gw.MDF_T, facecolor="#e6c983", edgecolor="#333", lw=1.0, zorder=4))
    # stage
    ax.add_patch(Rectangle((-30, 0), 60, gw.STAGE_HEIGHT_MIN, facecolor="#e74c3c", alpha=0.15, edgecolor="#c0392b", lw=1.2, zorder=5))
    ax.add_patch(Rectangle((-30, gw.STAGE_HEIGHT_MIN), 60, gw.STAGE_HEIGHT_MAX - gw.STAGE_HEIGHT_MIN, facecolor="none", edgecolor="#c0392b", lw=0.8, ls="--", zorder=5))
    ax.text(0, 42, "LT60-LM\nh 80-90", ha="center", va="center", fontsize=6.8, color="#c0392b", zorder=6)
    # plates: Y, R edge-on thin strips; X, Z face-on outlines
    ax.add_patch(Rectangle((gw.Y_PLATE_Y[0], gw.Y_PANEL_Z[0]), 5, gw.Y_PANEL_Z[1] - gw.Y_PANEL_Z[0], facecolor=COLORS["motor_plate_Y"], edgecolor="#333", lw=0.9, alpha=0.95, zorder=5))
    ax.add_patch(Rectangle((gw.R_PLATE_Y[0], gw.R_PANEL_Z[0]), 5, gw.R_PANEL_Z[1] - gw.R_PANEL_Z[0], facecolor=COLORS["motor_plate_R"], edgecolor="#333", lw=0.9, alpha=0.95, zorder=5))
    for key, col in (("motor_plate_X", COLORS["motor_plate_X"]), ("motor_plate_Z", COLORS["motor_plate_Z"])):
        draw_poly(ax, PARTS_BY_KEY[key].poly, face=col, edge="#333", lw=0.8, alpha=0.55, zorder=4)
    # couplers: Y, R side rectangles; X, Z end-on circles
    ax.add_patch(Rectangle((gw.Y_COUPLER[0], gw.Y_Z - 9), gw.Y_COUPLER[1] - gw.Y_COUPLER[0], 18, facecolor=KNOB_COL, edgecolor="#2c3e50", lw=0.9, alpha=0.9, zorder=6))
    ax.add_patch(Rectangle((gw.R_COUPLER[0], gw.R_Z - 9), gw.R_COUPLER[1] - gw.R_COUPLER[0], 18, facecolor=KNOB_COL, edgecolor="#2c3e50", lw=0.9, alpha=0.9, zorder=6))
    ax.add_patch(Circle((gw.X_U, gw.X_Z), 9, fill=False, ec=KNOB_COL, lw=1.0, zorder=6))
    ax.add_patch(Circle((gw.Z_U, gw.Z_Z), 9, fill=False, ec=KNOB_COL, lw=1.0, zorder=6))
    # motors: Y, R side view; X, Z end-on squares
    by = META["knobs"]["Y"]["body"]; br = META["knobs"]["R"]["body"]; bx = META["knobs"]["X"]["body"]; bz = META["knobs"]["Z"]["body"]
    ax.add_patch(Rectangle((by["y"][0], by["z"][0]), by["y"][1] - by["y"][0], by["z"][1] - by["z"][0], facecolor=MOTOR_COL["Y"], edgecolor="#1b2631", lw=1.0, alpha=0.72, zorder=8))
    ax.add_patch(Rectangle((br["y"][0], br["z"][0]), br["y"][1] - br["y"][0], br["z"][1] - br["z"][0], facecolor=MOTOR_COL["R"], edgecolor="#1b2631", lw=1.0, alpha=0.72, zorder=8))
    ax.add_patch(Rectangle((bx["y"][0], bx["z"][0]), bx["y"][1] - bx["y"][0], bx["z"][1] - bx["z"][0], facecolor=MOTOR_COL["X"], edgecolor="#1b2631", lw=1.0, alpha=0.72, zorder=8))
    ax.add_patch(Rectangle((bz["y"][0], bz["z"][0]), bz["y"][1] - bz["y"][0], bz["z"][1] - bz["z"][0], facecolor=MOTOR_COL["Z"], edgecolor="#1b2631", lw=1.0, alpha=0.72, zorder=8))
    ax.text((by["y"][0] + by["y"][1]) / 2, (by["z"][0] + by["z"][1]) / 2, "Y motor\ny -145.1..-104.6", ha="center", va="center", fontsize=6.0, color="white", weight="bold", zorder=9)
    ax.text((br["y"][0] + br["y"][1]) / 2, (br["z"][0] + br["z"][1]) / 2, "R motor\ny -126.8..-86.3", ha="center", va="center", fontsize=6.0, color="white", weight="bold", zorder=9)
    ax.text((bx["y"][0] + bx["y"][1]) / 2, (bx["z"][0] + bx["z"][1]) / 2, "X", ha="center", va="center", fontsize=7.5, color="white", weight="bold", zorder=9)
    ax.text((bz["y"][0] + bz["y"][1]) / 2, (bz["z"][0] + bz["z"][1]) / 2, "Z", ha="center", va="center", fontsize=7.5, color="white", weight="bold", zorder=9)
    ax.axhline(0, color="#666", lw=0.6); ax.axhline(gw.BENCH_Z, color="#666", lw=0.6)
    ax.set_xlim(-160, 72); ax.set_ylim(-64, 108)
    ax.set_aspect("equal"); ax.grid(True, color="#ececec", lw=0.5, zorder=0)
    ax.set_xlabel("Y (mm, front=-Y, back=+Y)"); ax.set_ylabel("Z (mm, 0 = deck top)")
    ax.set_title("RIGHT ELEVATION (from +X) - X & R at front, Z near centre", fontsize=8.2, weight="bold")
    if show_dims:
        ax.annotate("right-wall notch y -64..-20, z -13..-5\n(clears low X motor)", xy=(-42, -9), xytext=(-150, 60), fontsize=6.1, color="#a04000",
                    arrowprops=dict(arrowstyle="->", color="#a04000", lw=0.8))
        ax.annotate("open back: deck ends y=+42\n(arm keep-out starts ~y=+45)", xy=(30, 2), xytext=(34, 46), fontsize=6.1, color="#7a5b1e",
                    arrowprops=dict(arrowstyle="->", color="#7a5b1e", lw=0.8))
        ax.annotate("Y plate & R plate\n(y -104.6..-99.6 / -86.3..-81.3)", xy=(-86, 80), xytext=(-152, 92), fontsize=6.1, color="#2c3e50",
                    arrowprops=dict(arrowstyle="->", color="#2c3e50", lw=0.8))


# ------------------------------------------------------------------ SHEET LAYOUT
def plot_sheet(ax):
    ax.add_patch(Rectangle((0, 0), SW, SH, fill=False, ec="#222", lw=1.5))
    for p, q, dx, dy in PLACED:
        col = COLORS.get(p.key, "#dddddd")
        draw_poly(ax, p.poly, dx, dy, face=col, lw=0.9, alpha=0.95)
        ax.text(dx + (p.poly.bounds[0] + p.poly.bounds[2]) / 2,
                dy + (p.poly.bounds[1] + p.poly.bounds[3]) / 2,
                f"{p.key}\n#{q + 1}", ha="center", va="center", fontsize=7, color="#111")
    ax.set_xlim(-10, SW + 10); ax.set_ylim(-10, SH + 10)
    ax.set_aspect("equal")
    ax.set_title(f"CUT-SHEET LAYOUT - 5 mm MDF, {SW:.0f} x {SH:.0f} mm sheet (8 pieces; CUT layer)", fontsize=10, weight="bold")
    ax.set_xlabel("mm"); ax.set_ylabel("mm")


# ------------------------------------------------------------------ PDF PAGES
def draw_page_cover(pdf):
    fig = plt.figure(figsize=(8.27, 11.69))
    fig.text(0.5, 0.962, "MOTORISED LT60-LM STAGE - 5 mm MDF STAGE PLATFORM (Rev. D)", ha="center", fontsize=12.5, weight="bold", color="#1b2631")
    fig.text(0.5, 0.941, "Laser-cutting manufacturer package  |  Units: mm  |  Material: 5.0 mm MDF  |  Rev. D: layer rotation layout - X right, Y front, Z LEFT, R front; all motors unrolled", ha="center", fontsize=7.2, color="#34495e")
    lines = [
        ("WHAT TO MAKE", "h"),
        (f"All 8 pieces from 5.0 mm MDF on ONE {SW:.0f} x {SH:.0f} mm sheet. Use dxf/MDF5_CutSheet_ALL.dxf or the individual dxfs in dxf/. Layer CUT = closed polylines; layer NOTES = labels/border only.", "t"),
        ("", "t"),
        ("REV. D - WHAT CHANGED (layer-rotation layout, confirmed on the real stage)", "h"),
        ("- Stage: manufacturer LT60-LM (SELN). Its three layers (LY60-LM XY bottom, LZ60 Z middle, RS60-L R top) bolt through centred 50x50 mm 4-hole patterns, so each layer can be re-bolted in 0/90/180/270 deg.", "t"),
        ("- XY stage LY60-LM stays as delivered: X-axis knob RIGHT (height 11 mm above stage bottom), Y-axis knob FRONT (h 23).", "t"),
        ("- LZ60 Z stage is FLIPPED 180 deg about the vertical axis on the XY top: Z-axis knob LEFT (axis y=+12, h 41.5), pointing -X.", "t"),
        ("- RS60-L rotary stage is put back on top in its original (front) orientation: R fine knob FRONT (x -36, h 70.05). R stays on top.", "t"),
        ("- Result: X motor right, Z motor left, Y + R motors front (vertical gap 4.75 mm, as before). All 4 motors axis-aligned (unrolled) with STANDARD 31.6 mm couplers: StageCoupler.stl x3 (X, Y, Z; O13.3 knob bore) + StageCoupler_R.stl x1 (R; O9.6 knob bore).", "t"),
        ("- No RM parts, no long coupler, no rolled motors.", "t"),
        ("", "t"),
        ("WOOD FRAME", "h"),
        ("- Deck 245 x 154 mm (x -128..117, y -112..42), 5 mm MDF, top 55 mm above bench. Optical axis / LT60 table centre at (0,0). O52 light hole at (0,0); 4x O4.6 stage holes on 50x50 (+-25,+-25).", "t"),
        ("- Walls (5 mm MDF, 50 mm body + 5 mm tabs, standing on bench): LEFT wall x -128..-123, RIGHT wall x 112..117 (with a top relief notch y -64..-20, z -13..-5 for the low X motor), FRONT wall y -112..-107 between them. Open back (+Y): deck stops at y=+42, ahead of the microscope arm (~y=+45).", "t"),
        ("- Deck cut-outs: 8 wall-tab slots; 6 plate-tab slots (Y, R, Z); and an open notch at the right edge x 92..117, y -70.5..-13.5 for plate X and the low X motor.", "t"),
        ("- Motor plates (5 mm MDF, vertical, tabs into deck slots unless noted): X plate x 99.6..104.6, y -70..-14, z -9..39 (no tabs, hangs through deck notch); Y plate y -104.6..-99.6, x -70..-14, z 0..44; R plate y -86.3..-81.3, x -64..-8, z 0..97; Z plate x -118.1..-113.1, y -16..40, z 0..70.", "t"),
        ("", "t"),
        ("HOW IT GOES TOGETHER", "h"),
        ("1. Cut all 8 MDF pieces; test one tab/slot on scrap (slot width = nominal 5.0 mm). Glue the two side walls and front wall into the deck slots, standing on the bench: U-frame open at +Y, deck top 55 mm above bench.", "t"),
        ("2. Lower the frame over the microscope base from the front. Estimated base 220 x 140 (x -110..110, y -60..80): wall clearances 13 mm (left), 2 mm (right), 47 mm (front wall ahead of base). The deck stays 15 mm above the estimated 35 mm base top (optional: add scrap MDF packers on the base top if you want it to rest there).", "t"),
        ("3. On the LT60-LM: unbolt the LZ60 Z stage from the XY top, turn it 180 deg about vertical and re-bolt the same 4 holes. Keep RS60-L on top in its original front orientation. Mount the stage on the deck with 4x M4 through (+-25,+-25), heads flush/counterbored from BELOW (optical axis at (0,0)).", "t"),
        ("4. Plates: insert the tabs into the deck slots and glue. Plate X drops into the right-edge notch (its lower M3 screws at z -4.5 are reached through the notch from below/inside); plate Y and plate R are both at the front (13.3 mm apart); plate Z is on the left, 4.9 mm from the left wall.", "t"),
        ("5. Motors: bolt 4x NEMA 17 (17HS4401, 42.3 x 42.3 x 40.5, 31x31 M3 holes) to the plates: X face x=104.6, Y face y=-104.6, R face y=-86.3, Z face x=-118.1. All unrolled (0 deg). Use M3 x 12 screws; nuts/washers on the inboard side of each plate (plate X's lower pair is inside the deck notch).", "t"),
        ("6. Couplers (3D printed, 31.6 mm, O18): StageCoupler x3 (X, Y, Z: O13.3 knob bore) + StageCoupler_R x1 (R: O9.6 knob bore). Shaft engagement 9 mm; knob engagement 15 mm. Same as before for X/Y/R; Z now uses the short coupler on the LEFT-side knob.", "t"),
        ("", "t"),
        ("HEIGHTS / CLEARANCES (stage frame: deck top z=0, bench z=-55)", "h"),
        ("- Deck top 55 mm above bench. LT60-LM table top = 135..145 mm above bench (80 mm at modeled Z + 10 mm Z travel) -> matches photo-estimated focused slide plane ~140 mm.", "t"),
        ("- X motor (right-low): body x 104.6..145.1, y -63.2..-20.9, z -10.15..32.15; lowest = 44.85 mm above bench = 9.85 mm above the 35 mm base-top estimate. Crosses deck plane and right wall plane only through the deck notch and the 8 mm deep right-wall notch.", "t"),
        ("- Y motor (front): y -145.1..-104.6, x -63.2..-20.9, z 1.85..44.15 (56.85..99.15 above bench); entirely in front of the base.", "t"),
        ("- R motor (front-high): y -126.8..-86.3, x -57.2..-14.9, z 48.9..91.2 (103.9..146.2 above bench); 4.75 mm above Y motor, entirely in front of the base.", "t"),
        ("- Z motor (LEFT): x -158.6..-118.1, y -9.2..33.2, z 20.35..62.65 (75.35..117.65 above bench); 8.1 mm outside the base left edge (-110), 4.9 mm clear of the left wall (wall is below deck only).", "t"),
        ("- Couplers above deck: X lowest z 2.0, Y 14.0, R 61.05, Z 32.5 mm. Plate Y top z 44 clears R motor bottom z 48.9 by 4.9 mm.", "t"),
        ("", "t"),
        ("ESTIMATES / TO VERIFY", "h"),
        ("- Microscope base top (~35 mm), base depth position (y -60..+80), arm front (~y=+45, x -30..35) are PHOTO-SCALED estimates, not official drawings. Deck height 55 is chosen so table top lands ~135-145 mm and the low X motor clears a 35 mm base top. Measure base top -> focused slide (photo estimate ~105 mm above base top = ~140 mm above bench) before final assembly; if base top is higher, deck simply sits higher/clearance drops.", "t"),
        ("- Interface rotation (50x50 mm centred 4-hole patterns) was verified by the team on the real stage. 45 deg or arbitrary relative angles are NOT possible without an adapter plate.", "t"),
        ("- Stage table top is solid in CAD except a small centre hole: add a bored sample plate / check transmitted light path.", "t"),
    ]
    wrap_n = 148
    blocks = []
    n_lines = 0
    n_heads = 0
    for text, kind in lines:
        if kind == "h":
            blocks.append(("h", [text])); n_heads += 1
        else:
            w = textwrap.wrap(text, width=wrap_n) if text else [""]
            blocks.append(("t", w)); n_lines += len(w)
    top, bot = 0.905, 0.030
    head_step = 0.0170
    avail = top - bot - n_heads * head_step
    line_step = min(0.0145, avail / max(n_lines, 1))
    fs = 6.6 if line_step >= 0.0125 else 6.1
    y = top
    for kind, ws in blocks:
        if kind == "h":
            fig.text(0.06, y, ws[0], fontsize=8.7, weight="bold", family="DejaVu Sans", color="#111", va="top"); y -= head_step
        else:
            for w in ws:
                fig.text(0.06, y, w, fontsize=fs, family="DejaVu Sans", color="#111", va="top"); y -= line_step
            if ws != [""]:
                y -= line_step * 0.12
    pdf.savefig(fig); plt.close(fig)


def draw_page_cutlist(pdf):
    fig = plt.figure(figsize=(11.69, 8.27))
    fig.text(0.5, 0.972, "CUT LIST & SHEET LAYOUT - 5 mm MDF (Rev. D)", ha="center", fontsize=13, weight="bold")
    # header row
    cols = [(0.04, "Part (dxf)"), (0.205, "Qty"), (0.245, "Size (mm)"), (0.325, "Thick."), (0.365, "Notes")]
    y = 0.935
    for x, t in cols:
        fig.text(x, y, t, fontsize=7.2, weight="bold", family="DejaVu Sans", va="top")
    y -= 0.016
    fig.add_artist(plt.Line2D([0.04, 0.97], [y + 0.003, y + 0.003], color="#333", lw=0.8, transform=fig.transFigure))
    y -= 0.006
    bottoms = []
    for p in PARTS:
        lines = textwrap.wrap(p.notes, width=96)
        fig.text(0.04, y, p.key, fontsize=6.7, weight="bold", family="DejaVu Sans", va="top")
        fig.text(0.205, y, str(p.qty), fontsize=6.7, family="DejaVu Sans", va="top")
        fig.text(0.245, y, f"{p.w:.1f} x {p.h:.1f}", fontsize=6.7, family="DejaVu Sans", va="top")
        fig.text(0.325, y, "5.0", fontsize=6.7, family="DejaVu Sans", va="top")
        yy = y
        for ln in lines:
            fig.text(0.365, yy, ln, fontsize=6.5, family="DejaVu Sans", va="top")
            yy -= 0.0128
        y = yy - 0.004
        fig.add_artist(plt.Line2D([0.04, 0.97], [y + 0.004, y + 0.004], color="#bbbbbb", lw=0.4, transform=fig.transFigure))
        y -= 0.006
    # sheet layout axes at bottom
    ax2 = fig.add_axes([0.10, 0.02, 0.80, max(0.10, y - 0.02 - 0.055)])
    plot_sheet(ax2)
    pdf.savefig(fig); plt.close(fig)


def draw_page_views(pdf):
    fig = plt.figure(figsize=(11.69, 8.27))
    fig.text(0.5, 0.985, "ASSEMBLY VIEWS (Rev. D) - X right, Y front, Z LEFT (Z stage flipped 180°), R front; all motors unrolled",
             ha="center", fontsize=10.0, weight="bold", family="DejaVu Sans")
    ax1 = fig.add_axes([0.02, 0.50, 0.57, 0.42]); plot_top(ax1, show_dims=False)
    ax2 = fig.add_axes([0.615, 0.53, 0.37, 0.38]); plot_front(ax2, show_dims=False)
    ax3 = fig.add_axes([0.025, 0.035, 0.52, 0.385]); plot_right(ax3, show_dims=False)
    ax4 = fig.add_axes([0.56, 0.015, 0.42, 0.44]); ax4.axis("off")
    steps = [
        "ASSEMBLY NOTES (Rev. D)",
        "1. Cut 8 MDF pieces; test one tab/slot.",
        "2. On the LT60-LM: unbolt the LZ60 Z stage from the",
        "   XY top, turn it 180° about vertical, re-bolt the",
        "   same 4 holes. Keep RS60-L on top in its original",
        "   front orientation. XY stage untouched.",
        "   => X RIGHT (h11) · Y FRONT (h23) · Z LEFT (h41.5)",
        "      · R FRONT (h70.05).",
        "3. Glue walls into deck slots (stand on bench).",
        "   U-frame open back (+Y). Deck top 55 mm above bench.",
        "4. Mount stage on deck: 4x M4 on 50x50, optical axis",
        "   at (0,0), heads flush/counterbore from below.",
        "5. Plate X drops through right-edge deck notch; plate",
        "   Y and plate R at front (13.3 mm apart); plate Z left.",
        "6. All four motors unrolled; standard 31.6 mm couplers:",
        "   StageCoupler x3 (X, Y, Z) + StageCoupler_R x1 (R).",
    ]
    for i, st in enumerate(steps):
        ax4.text(0.0, 0.995 - i * 0.060, st, fontsize=7.4, weight="bold" if i == 0 else "normal",
                 family="DejaVu Sans", va="top", transform=ax4.transAxes)
    fig.savefig(os.path.join(DRAW, "Assembly_Views.png"), dpi=170)
    pdf.savefig(fig); plt.close(fig)


def draw_iso(pdf):
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    fig = plt.figure(figsize=(10.8, 7.2))
    ax = fig.add_subplot(111, projection="3d")
    ax.set_title("SCHEMATIC ISOMETRIC (Rev. D) - X right, Z LEFT, Y + R front; standard short couplers", fontsize=10.2, weight="bold")

    def box_prism(x0, x1, y0, y1, z0, z1, color, alpha=0.75, ec="#333", lw=0.6):
        verts = [[(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)],
                 [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)],
                 [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)],
                 [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)],
                 [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)],
                 [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)]]
        ax.add_collection3d(Poly3DCollection(verts, facecolors=color, edgecolors=ec, linewidths=lw, alpha=alpha))

    box_prism(gw.BASE_X0, gw.BASE_X1, gw.BASE_Y0, gw.BASE_Y1, gw.BENCH_Z, gw.BASE_TOP_Z, "#85c1e9", 0.22, ec="#2e86c1", lw=0.8)
    box_prism(gw.LEFT_WALL_X[0], gw.LEFT_WALL_X[1], gw.DECK_Y0, gw.DECK_Y1, gw.BENCH_Z, -5, "#c8a258", 0.85)
    box_prism(gw.RIGHT_WALL_X[0], gw.RIGHT_WALL_X[1], gw.DECK_Y0, gw.DECK_Y1, gw.BENCH_Z, -5, "#c8a258", 0.85)
    box_prism(gw.LEFT_WALL_X[1], gw.RIGHT_WALL_X[0], gw.FRONT_WALL_Y[0], gw.FRONT_WALL_Y[1], gw.BENCH_Z, -5, "#b08a44", 0.85)
    box_prism(gw.DECK_X0, gw.DECK_X1, gw.DECK_Y0, gw.DECK_Y1, -5, 0, "#e6c983", 0.45)
    box_prism(-30, 30, -30, 30, 0, gw.STAGE_HEIGHT_MIN, "#e74c3c", 0.20, ec="#c0392b", lw=0.9)
    ax.text(0, -32, gw.STAGE_HEIGHT_MIN + 6, "LT60-LM", color="#c0392b", fontsize=8)
    # plates
    box_prism(gw.X_PLATE_X[0], gw.X_PLATE_X[1], gw.X_PANEL_Y[0], gw.X_PANEL_Y[1], gw.X_PANEL_Z[0], gw.X_PANEL_Z[1], COLORS["motor_plate_X"], 0.85)
    box_prism(gw.Y_PANEL_X[0], gw.Y_PANEL_X[1], gw.Y_PLATE_Y[0], gw.Y_PLATE_Y[1], 0, gw.Y_PANEL_Z[1], COLORS["motor_plate_Y"], 0.85)
    box_prism(gw.R_PANEL_X[0], gw.R_PANEL_X[1], gw.R_PLATE_Y[0], gw.R_PLATE_Y[1], 0, gw.R_PANEL_Z[1], COLORS["motor_plate_R"], 0.85)
    box_prism(gw.Z_PLATE_X[0], gw.Z_PLATE_X[1], gw.Z_PANEL_Y[0], gw.Z_PANEL_Y[1], 0, gw.Z_PANEL_Z[1], COLORS["motor_plate_Z"], 0.85)
    # couplers
    box_prism(gw.X_COUPLER[0], gw.X_COUPLER[1], gw.X_U - 9, gw.X_U + 9, gw.X_Z - 9, gw.X_Z + 9, KNOB_COL, 0.9)
    box_prism(gw.Y_U - 9, gw.Y_U + 9, gw.Y_COUPLER[0], gw.Y_COUPLER[1], gw.Y_Z - 9, gw.Y_Z + 9, KNOB_COL, 0.9)
    box_prism(gw.R_U - 9, gw.R_U + 9, gw.R_COUPLER[0], gw.R_COUPLER[1], gw.R_Z - 9, gw.R_Z + 9, KNOB_COL, 0.9)
    box_prism(gw.Z_COUPLER[0], gw.Z_COUPLER[1], gw.Z_U - 9, gw.Z_U + 9, gw.Z_Z - 9, gw.Z_Z + 9, KNOB_COL, 0.9)
    # motors
    for nm in ("X", "Y", "R", "Z"):
        b = META["knobs"][nm]["body"]
        box_prism(b["x"][0], b["x"][1], b["y"][0], b["y"][1], b["z"][0], b["z"][1], MOTOR_COL[nm], 0.8)
    ax.text(-160, -150, 100, "motors: X=teal  Y=blue  R=purple  Z=orange", color="#222", fontsize=7.5)
    ax.set_xlim(-170, 160); ax.set_ylim(-150, 92); ax.set_zlim(-58, 100)
    ax.set_box_aspect((330, 242, 158))
    ax.view_init(elev=24, azim=-138)
    ax.set_xlabel("X"); ax.set_ylabel("Y"); ax.set_zlabel("Z")
    fig.tight_layout()
    fig.savefig(os.path.join(PREV, "assembly_iso.png"), dpi=170)
    pdf.savefig(fig); plt.close(fig)


def main():
    for fn, plotter in [("plan_top.png", plot_top), ("front_view.png", plot_front), ("right_view.png", plot_right)]:
        fig, ax = plt.subplots(figsize=(12, 7.5))
        plotter(ax, show_dims=True)
        fig.tight_layout()
        fig.savefig(os.path.join(PREV, fn), dpi=170)
        plt.close(fig)
    fig, ax = plt.subplots(figsize=(12, 7))
    plot_sheet(ax); fig.tight_layout()
    fig.savefig(os.path.join(PREV, "sheet_layout.png"), dpi=170)
    fig.savefig(os.path.join(DRAW, "CutSheet_Layout.png"), dpi=170)
    plt.close(fig)

    pdf_path = os.path.join(DRAW, "MDF5_Manufacturer_Package.pdf")
    with PdfPages(pdf_path) as pdf:
        draw_page_cover(pdf)
        draw_page_cutlist(pdf)
        draw_page_views(pdf)
        draw_iso(pdf)
    print("Wrote", pdf_path)
    print("Preview PNGs in", PREV)


if __name__ == "__main__":
    main()
