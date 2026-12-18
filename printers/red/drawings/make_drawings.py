#!/usr/bin/env python3
"""Draws the Red frame and panel plans from the dimensions in ../frame.md.

Run from anywhere:  python3 make_drawings.py
Needs matplotlib. Writes five PNG files next to this script.

If a dimension in frame.md changes, change it in the DIMENSIONS block
below and run the script again, so the drawings always match the text.
"""

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Polygon, Rectangle

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- DIMENSIONS
# All sizes in mm. x across the width, y front (0) to back, z up from the
# bottom of the uprights.
W = 550                  # outside size, x and y
H = 655                  # upright length
U = 40                   # 4040 section
CLEAR = W - 2 * U        # 470, clear between uprights, also member length
Z_BOT = (0, 40)          # bottom frame
Z_FLOOR = (105, 125)     # floor ring, 2040 laid flat, underside at 105
Z_TOP = (615, 655)       # top frame
BRACKET = 30             # corner bracket leg, schematic size only

PANEL_T = 3              # panel thickness, 3 mm aluminium
HOLE_D = 5.5             # M5 clearance
U_X = (10, 30, 520, 540)                      # screw columns on the uprights
U_Z = (72, 174, 272, 370, 468, 566)           # screw rows on the uprights
M_X = (75, 175, 275, 375, 475)                # screw columns on the member lines
M_Z = {"T": 625, "F": 115, "B": 30}           # top, floor ring, bottom lines
NO_HOLE_BANDS = ((0, 50), (95, 135), (605, 655))   # bolt-head bands on uprights
# --------------------------------------------------------------------------

FOOT = ("Voron 2.4 350 'Monolith 2.4' custom 4040 PG20 frame. All dimensions in mm. "
        "Schematic, nominal until the open items in frame.md are closed. "
        "Drawn by make_drawings.py.")

INK = "#222222"
DIM = "#444444"
C_UP = "#b9c3cc"        # 4040 extrusion
C_FLOOR = "#d8e3c4"     # 2040 floor ring
C_BRACKET = "#e8a33d"
GROUP_COLOUR = {"U": "#1f6fb5", "T": "#c8372d", "F": "#2e8b3d", "B": "#7a4fb0"}


def frame(fig, title):
    fig.text(0.5, 0.985, title, ha="center", va="top", fontsize=12, weight="bold", color=INK)
    fig.text(0.5, 0.01, FOOT, ha="center", va="bottom", fontsize=6.5, color="#666666", wrap=True)


def hdim(ax, x0, x1, y, text, fs=8, above=True):
    ax.annotate("", xy=(x0, y), xytext=(x1, y),
                arrowprops=dict(arrowstyle="<->", lw=0.8, color=DIM, shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, y + (4 if above else -4), text, ha="center",
            va="bottom" if above else "top", fontsize=fs, color=INK)


def vdim(ax, x, y0, y1, text, fs=8, left=True):
    ax.annotate("", xy=(x, y0), xytext=(x, y1),
                arrowprops=dict(arrowstyle="<->", lw=0.8, color=DIM, shrinkA=0, shrinkB=0))
    ax.text(x + (-4 if left else 4), (y0 + y1) / 2, text, ha="right" if left else "left",
            va="center", fontsize=fs, color=INK, rotation=90)


def tri(ax, x, y, dx, dy):
    """Corner bracket drawn as a small right triangle with its corner at x, y."""
    ax.add_patch(Polygon([(x, y), (x + dx, y), (x, y + dy)], closed=True,
                         fc=C_BRACKET, ec=INK, lw=0.6, zorder=5))


# ------------------------------------------------------------------ elevation
def elevation():
    fig, ax = plt.subplots(figsize=(10, 8.8))
    fig.subplots_adjust(left=0.02, right=0.98, top=0.93, bottom=0.05)
    ax.set_aspect("equal")
    ax.axis("off")

    for x in (0, W - U):
        ax.add_patch(Rectangle((x, 0), U, H, fc=C_UP, ec=INK, lw=1))
    for z0, z1 in (Z_BOT, Z_TOP):
        ax.add_patch(Rectangle((U, z0), CLEAR, z1 - z0, fc=C_UP, ec=INK, lw=1))
    ax.add_patch(Rectangle((U, Z_FLOOR[0]), CLEAR, Z_FLOOR[1] - Z_FLOOR[0], fc=C_FLOOR, ec=INK, lw=1))

    # Inside corner brackets: 4 top, 4 bottom, 4 under the floor ring.
    # The front view shows the two front corners of each level.
    for x, sx in ((U, 1), (W - U, -1)):
        ax.add_patch(Polygon([(x, Z_TOP[0]), (x + sx * BRACKET, Z_TOP[0]), (x, Z_TOP[0] - BRACKET)],
                             fc=C_BRACKET, ec=INK, lw=0.6, zorder=5))
        ax.add_patch(Polygon([(x, Z_BOT[1]), (x + sx * BRACKET, Z_BOT[1]), (x, Z_BOT[1] + BRACKET)],
                             fc=C_BRACKET, ec=INK, lw=0.6, zorder=5))
        ax.add_patch(Polygon([(x, Z_FLOOR[0]), (x + sx * BRACKET, Z_FLOOR[0]), (x, Z_FLOOR[0] - BRACKET)],
                             fc=C_BRACKET, ec=INK, lw=0.6, zorder=5))

    # Height chain on the left
    zs = [Z_BOT[0], Z_BOT[1], Z_FLOOR[0], Z_FLOOR[1], Z_TOP[0], Z_TOP[1]]
    ax.plot([-40, -40], [zs[0], zs[-1]], color=DIM, lw=0.8)
    for z in zs:
        ax.plot([-48, -32], [z, z], color=DIM, lw=0.8)
    for a, b in zip(zs, zs[1:]):
        ax.text(-54, (a + b) / 2, str(b - a), ha="right", va="center", fontsize=8, color=INK)
    vdim(ax, -105, 0, H, str(H) + " overall", fs=8.5)

    # Width dimensions underneath
    ax.plot([0, W], [-34, -34], color=DIM, lw=0.8)
    for x in (0, U, W - U, W):
        ax.plot([x, x], [-42, -26], color=DIM, lw=0.8)
    ax.text(U / 2, -48, str(U), ha="center", va="top", fontsize=8)
    ax.text(W / 2, -48, str(CLEAR) + " clear between uprights", ha="center", va="top", fontsize=8)
    ax.text(W - U / 2, -48, str(U), ha="center", va="top", fontsize=8)
    hdim(ax, 0, W, -92, str(W) + " outside", fs=8.5, above=False)

    # Zone labels on the right
    labels = [
        ((Z_TOP[0] + Z_TOP[1]) / 2, "Top frame, 4040 members"),
        ((Z_FLOOR[1] + Z_TOP[0]) / 2, "Clear height 490, frame clearance\n(Z travel is set by the 400 mm Z rails)"),
        ((Z_FLOOR[0] + Z_FLOOR[1]) / 2, "Floor ring, 2040 laid flat, underside at z = 105"),
        ((Z_BOT[1] + Z_FLOOR[0]) / 2 - 4, "Bay 65: PSU, relay, wiring"),
        ((Z_BOT[0] + Z_BOT[1]) / 2, "Bottom frame, 4040 members"),
    ]
    for z, text in labels:
        ax.plot([W + 6, W + 22], [z, z], color=DIM, lw=0.6)
        ax.text(W + 28, z, text, va="center", fontsize=8, color=INK)

    ax.text(W + 28, -30, "3 mm aluminium sheet bolted under the bottom frame",
            va="center", fontsize=8, color=INK)
    ax.plot([W + 6, W + 22], [-2, -2], color=DIM, lw=0.6)
    ax.plot([W + 22, W + 28], [-2, -30], color=DIM, lw=0.6)

    # Legend
    ax.legend(handles=[Patch(fc=C_UP, ec=INK, label="4040 PG20"),
                       Patch(fc=C_FLOOR, ec=INK, label="2040 PG20"),
                       Patch(fc=C_BRACKET, ec=INK, label="Aluminium corner bracket, inside corner")],
              loc="lower center", bbox_to_anchor=(0.42, 0.0), ncol=3, frameon=False, fontsize=8)

    ax.text(W / 2, H + 30, "Front view. The side view has the same outline (550 deep).",
            ha="center", fontsize=8.5, style="italic", color=INK)
    ax.set_xlim(-135, 950)
    ax.set_ylim(-175, H + 50)
    frame(fig, "Frame elevation")
    fig.savefig(os.path.join(OUT, "frame-elevation.png"), dpi=170)
    plt.close(fig)


# ----------------------------------------------------------------------- plan
def plan_level(ax, title, member_fc, member_label):
    ax.set_aspect("equal")
    ax.axis("off")
    # members between the uprights
    ax.add_patch(Rectangle((U, 0), CLEAR, U, fc=member_fc, ec=INK, lw=1))          # front
    ax.add_patch(Rectangle((U, W - U), CLEAR, U, fc=member_fc, ec=INK, lw=1))      # back
    ax.add_patch(Rectangle((0, U), U, CLEAR, fc=member_fc, ec=INK, lw=1))          # left
    ax.add_patch(Rectangle((W - U, U), U, CLEAR, fc=member_fc, ec=INK, lw=1))      # right
    for x in (0, W - U):
        for y in (0, W - U):
            ax.add_patch(Rectangle((x, y), U, U, fc=C_UP, ec=INK, lw=1))
    # inside corner brackets
    tri(ax, U, U, BRACKET, BRACKET)
    ax.add_patch(Polygon([(W - U, U), (W - U - BRACKET, U), (W - U, U + BRACKET)], fc=C_BRACKET, ec=INK, lw=0.6, zorder=5))
    ax.add_patch(Polygon([(U, W - U), (U + BRACKET, W - U), (U, W - U - BRACKET)], fc=C_BRACKET, ec=INK, lw=0.6, zorder=5))
    ax.add_patch(Polygon([(W - U, W - U), (W - U - BRACKET, W - U), (W - U, W - U - BRACKET)], fc=C_BRACKET, ec=INK, lw=0.6, zorder=5))

    hdim(ax, 0, W, -32, str(W) + " outside", above=False)
    hdim(ax, U, W - U, W + 22, str(CLEAR) + " clear")
    vdim(ax, -28, 0, W, str(W) + " outside")
    ax.text(U / 2, W + 8, str(U), ha="center", va="bottom", fontsize=7.5)
    ax.text(W / 2, W / 2, member_label, ha="center", va="center", fontsize=8.5, color=INK, linespacing=1.5)
    ax.text(W / 2, -62, "FRONT (door)", ha="center", va="top", fontsize=8, color="#666666")
    ax.text(W / 2, W + 52, "BACK", ha="center", va="bottom", fontsize=8, color="#666666")
    ax.set_title(title, fontsize=10, color=INK, pad=22)
    ax.set_xlim(-60, W + 20)
    ax.set_ylim(-80, W + 70)


def plan():
    fig, axes = plt.subplots(1, 2, figsize=(13, 7.4))
    fig.subplots_adjust(left=0.02, right=0.98, top=0.88, bottom=0.12, wspace=0.06)
    plan_level(axes[0], "Top frame and bottom frame level (plan view)", C_UP,
               "4 x 4040 members, 470 long\nbutt between the uprights\n(blind joints)\n\nY rails sit on the\nleft and right members")
    plan_level(axes[1], "Floor ring section at z = 105 to 125", C_FLOOR,
               "4 x 2040 members, 470 long\nlaid flat (40 wide, 20 high)\nblind joints plus angle brackets\n\nThe lower bracket row\nsits under the ring")
    fig.legend(handles=[Patch(fc=C_UP, ec=INK, label="4040 PG20"),
                        Patch(fc=C_FLOOR, ec=INK, label="2040 PG20"),
                        Patch(fc=C_BRACKET, ec=INK, label="Aluminium corner bracket (inside corners, 12 in total: 4 top, 4 bottom, 4 under the floor ring)")],
               loc="lower center", bbox_to_anchor=(0.5, 0.045), ncol=3, frameon=False, fontsize=8)
    frame(fig, "Frame plan views")
    fig.savefig(os.path.join(OUT, "frame-plan.png"), dpi=170)
    plt.close(fig)


# ------------------------------------------------------------- panel template
def panel_holes():
    holes = []
    for x in U_X:
        for z in U_Z:
            holes.append(("U", x, z))
    for group, z in M_Z.items():
        for x in M_X:
            holes.append((group, x, z))
    return holes


def panel_template():
    holes = panel_holes()
    assert len(holes) == 39, len(holes)
    assert all(0 < x < W and 0 < z < H for _, x, z in holes)
    # symmetric about the panel centre line
    assert sorted((g, x) for g, x, _ in holes if g == "U") == sorted((g, W - x) for g, x, _ in holes if g == "U")

    fig, ax = plt.subplots(figsize=(8.2, 10.0))
    fig.subplots_adjust(left=0.02, right=0.98, top=0.93, bottom=0.08)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Rectangle((0, 0), W, H, fc="#fafafa", ec=INK, lw=1.4))
    # frame behind the panel, for reference
    for x in (0, W - U):
        ax.add_patch(Rectangle((x, 0), U, H, fc="#e9edf0", ec="#9aa5ae", lw=0.8, ls="--"))
    for z0, z1, name in ((Z_TOP[0], Z_TOP[1], "top frame (behind)"),
                         (Z_FLOOR[0], Z_FLOOR[1], "floor ring (behind)"),
                         (Z_BOT[0], Z_BOT[1], "bottom frame (behind)")):
        ax.add_patch(Rectangle((U, z0), CLEAR, z1 - z0, fc="#e9edf0", ec="#9aa5ae", lw=0.8, ls="--"))
        ax.text(125, (z0 + z1) / 2, name, ha="center", va="center", fontsize=6.5, color="#8a949c", style="italic")
    # bolt-head bands on the uprights
    for x in (0, W - U):
        for z0, z1 in NO_HOLE_BANDS:
            ax.add_patch(Rectangle((x, z0), U, z1 - z0, fc="#f4c9c4", ec="none", hatch="////", alpha=0.7, zorder=2))
    # guide lines
    for x in U_X:
        ax.plot([x, x], [0, H], color="#cfd6dc", lw=0.5, ls=":", zorder=1)
    for z in M_Z.values():
        ax.plot([U, W - U], [z, z], color="#cfd6dc", lw=0.5, ls=":", zorder=1)
    # holes at true size
    for g, x, z in holes:
        ax.add_patch(plt.Circle((x, z), HOLE_D / 2, fc=GROUP_COLOUR[g], ec=GROUP_COLOUR[g], lw=0.4, zorder=6))
        ax.add_patch(plt.Circle((x, z), HOLE_D / 2 + 3.5, fc="none", ec=GROUP_COLOUR[g], lw=0.5, zorder=6))

    # x coordinates along the top
    for x in sorted(set(U_X) | set(M_X)):
        ax.text(x, H + 10, str(x), ha="center", va="bottom", fontsize=6.5, rotation=90, color=INK)
    # z coordinates: upright rows on the left, member lines on the right
    for z in U_Z:
        ax.text(-10, z, str(z), ha="right", va="center", fontsize=7, color=INK)
    for g, z in M_Z.items():
        ax.text(W + 10, z, "%s  z = %d" % (g, z), ha="left", va="center", fontsize=7.5, color=GROUP_COLOUR[g])
    ax.text(-10, H + 10, "z / x", ha="right", va="bottom", fontsize=6.5, color="#666666")

    hdim(ax, 0, W, -28, str(W), above=False)
    vdim(ax, -62, 0, H, str(H))
    ax.text(0, -2, "0,0", ha="left", va="top", fontsize=7, color="#666666")

    ax.legend(handles=[
        Line2D([], [], marker="o", ls="", color=GROUP_COLOUR["U"], label="U  uprights, 24 holes"),
        Line2D([], [], marker="o", ls="", color=GROUP_COLOUR["T"], label="T  top member line, 5 holes"),
        Line2D([], [], marker="o", ls="", color=GROUP_COLOUR["F"], label="F  floor ring line, 5 holes"),
        Line2D([], [], marker="o", ls="", color=GROUP_COLOUR["B"], label="B  bottom member line, 5 holes"),
        Patch(fc="#f4c9c4", ec="none", hatch="////", label="No holes: bolt-head bands, z 0-50, 95-135, 605-655"),
    ], loc="upper center", bbox_to_anchor=(0.5, -0.015), ncol=2, frameon=False, fontsize=7.5)

    ax.set_xlim(-95, W + 85)
    ax.set_ylim(-45, H + 50)
    frame(fig, "Panel template: 550 x 655 x 3 mm, 39 holes dia 5.5 (M5 clearance)")
    fig.text(0.5, 0.955, "P1 left, P2 right and P3 back all use this pattern. Coordinates from the lower left corner, "
             "symmetric about x = 275.", ha="center", va="top", fontsize=8, color=DIM)
    fig.savefig(os.path.join(OUT, "panel-template.png"), dpi=170)
    plt.close(fig)


# ------------------------------------------------------------ panel placement
def panel_placement():
    fig = plt.figure(figsize=(12, 8.4))
    ax = fig.add_axes([0.02, 0.06, 0.55, 0.84])
    ax.set_aspect("equal")
    ax.axis("off")

    # frame in plan
    for x in (0, W - U):
        for y in (0, W - U):
            ax.add_patch(Rectangle((x, y), U, U, fc=C_UP, ec=INK, lw=0.8))
    ax.add_patch(Rectangle((U, 0), CLEAR, U, fc="#e4e9ed", ec="#8d98a1", lw=0.6))
    ax.add_patch(Rectangle((U, W - U), CLEAR, U, fc="#e4e9ed", ec="#8d98a1", lw=0.6))
    ax.add_patch(Rectangle((0, U), U, CLEAR, fc="#e4e9ed", ec="#8d98a1", lw=0.6))
    ax.add_patch(Rectangle((W - U, U), U, CLEAR, fc="#e4e9ed", ec="#8d98a1", lw=0.6))

    panel_fc = "#1f4e79"
    ax.add_patch(Rectangle((-PANEL_T, 0), PANEL_T, W, fc=panel_fc, ec=panel_fc))             # P1
    ax.add_patch(Rectangle((W, 0), PANEL_T, W, fc=panel_fc, ec=panel_fc))                    # P2
    ax.add_patch(Rectangle((0, W), W, PANEL_T, fc=panel_fc, ec=panel_fc))                    # P3
    ax.plot([0, W], [0, 0], color=INK, lw=1.2, ls=(0, (6, 4)))
    ax.text(W / 2, -14, "FRONT: door (not drawn here)", ha="center", va="top", fontsize=8.5, color=INK)

    ax.text(-22, W / 2, "P1 left side   face at x = 0", rotation=90, ha="right", va="center", fontsize=9, color=panel_fc)
    ax.text(W + 25, W / 2, "P2 right side   face at x = 550", rotation=90, ha="left", va="center", fontsize=9, color=panel_fc)
    ax.text(W / 2, W + 25, "P3 back   face at y = 550", ha="center", va="bottom", fontsize=9, color=panel_fc)
    ax.text(W / 2, W / 2, "Panels sit on the outside faces\nof the frame. Corner brackets are\non the inside corners, so nothing\nstands proud of the extrusion.",
            ha="center", va="center", fontsize=8.5, color=INK, linespacing=1.6)

    ax.add_patch(Rectangle((-10, 500), 60, 60, fc="none", ec="#c8372d", lw=1, ls="--", zorder=6))
    ax.text(-14, 565, "A", color="#c8372d", fontsize=10, weight="bold", ha="right", va="bottom")

    hdim(ax, -PANEL_T, W + PANEL_T, -62, "556 wide with panels", above=False)
    vdim(ax, W + 75, 0, W + PANEL_T, "553 deep with panels (door excluded)", left=False)
    ax.set_xlim(-60, W + 105)
    ax.set_ylim(-95, W + 60)
    ax.set_title("Plan view, panel placement", fontsize=10, color=INK)

    # Detail A
    ax2 = fig.add_axes([0.62, 0.40, 0.34, 0.50])
    ax2.set_aspect("equal")
    ax2.add_patch(Rectangle((0, W - U), U, U, fc=C_UP, ec=INK, lw=1))                         # upright
    ax2.add_patch(Rectangle((0, 500), U, W - U - 500, fc="#e4e9ed", ec="#8d98a1", lw=0.8))    # left member
    ax2.add_patch(Rectangle((U, W - U), 50, U, fc="#e4e9ed", ec="#8d98a1", lw=0.8))           # back member
    ax2.add_patch(Rectangle((-PANEL_T, 500), PANEL_T, W - 500, fc=panel_fc, ec=panel_fc))     # P1
    ax2.add_patch(Rectangle((0, W), 50, PANEL_T, fc=panel_fc, ec=panel_fc))                   # P3
    ax2.add_patch(Rectangle((-PANEL_T, W), PANEL_T, PANEL_T, fc="none", ec="#c8372d", lw=1.2, ls="--", zorder=6))
    ax2.annotate("3 x 3 notch, empty", xy=(-PANEL_T / 2, W + PANEL_T / 2), xytext=(-8, 557),
                 fontsize=8, color="#c8372d", ha="left", va="bottom",
                 arrowprops=dict(arrowstyle="->", color="#c8372d", lw=0.9))
    ax2.text(-5.5, 525, "P1\n3 mm", rotation=90, ha="right", va="center", fontsize=8, color=panel_fc)
    ax2.text(24, 556.5, "P3  3 mm", ha="left", va="bottom", fontsize=8, color=panel_fc)
    ax2.text(U / 2, W - U / 2, "upright\n40 x 40", ha="center", va="center", fontsize=7.5, color=INK)
    ax2.set_xlim(-12, 50)
    ax2.set_ylim(500, 562)
    ax2.tick_params(labelsize=6)
    ax2.set_xlabel("x (mm)", fontsize=7)
    ax2.set_ylabel("y (mm)", fontsize=7)
    ax2.set_title("Detail A: back left corner (true shape, enlarged)", fontsize=9, color=INK)

    fig.text(0.62, 0.33, "P1 and P2 end at y = 550, where P3 begins.\n"
             "That leaves a 3 x 3 mm notch at each back corner.\n\n"
             "All three: 550 x 655 x 3 mm aluminium, 39 holes each,\n"
             "117 holes in total. 117 x M5x10 button head screws and\n"
             "117 roll-in T-nuts for the 6 mm slot.\n\n"
             "Drill through the slots with each panel clamped to the\n"
             "finished frame, or make a drilling template first.",
             fontsize=8.5, color=INK, va="top", linespacing=1.5)
    frame(fig, "Panel placement and corner detail")
    fig.savefig(os.path.join(OUT, "panel-placement.png"), dpi=170)
    plt.close(fig)


# ------------------------------------------------------------ upright machining
def upright_machining():
    """One upright with the nominal blind-joint bolt heights, before stagger."""
    zones = (
        ("Top frame joint", Z_TOP, (625, 645),
         "2 bolts per face\nat z = 625 and 645"),
        ("Floor ring joint", Z_FLOOR, (115,),
         "2 bolts per face, both at z = 115,\nside by side, 10 and 30 across the face"),
        ("Bottom frame joint", Z_BOT, (10, 30),
         "2 bolts per face\nat z = 10 and 30"),
    )
    n_per_face = sum(2 for _ in zones)
    assert n_per_face * 2 == 12          # 12 holes per upright, 6 on each outer face

    fig, ax = plt.subplots(figsize=(9, 10))
    fig.subplots_adjust(left=0.02, right=0.98, top=0.92, bottom=0.05)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Rectangle((0, 0), U, H, fc=C_UP, ec=INK, lw=1))
    for name, (z0, z1), heights, text in zones:
        ax.add_patch(Rectangle((0, z0), U, z1 - z0, fc="#f4c9c4", ec="none", hatch="////", alpha=0.7, zorder=2))
        zmid = (z0 + z1) / 2
        if len(heights) == 1:
            for x in (10, 30):
                ax.plot([x], [heights[0]], marker="o", ms=5, mfc="white", mec="#c8372d", mew=1.2, zorder=6)
        else:
            for z in heights:
                ax.plot([2, U - 2], [z, z], color="#c8372d", lw=1.4, zorder=6)
        # label and leader on the right
        ax.plot([U + 4, U + 28], [zmid, zmid], color=DIM, lw=0.6)
        ax.text(U + 34, zmid, "%s (z %d to %d)\n%s" % (name, z0, z1, text),
                va="center", fontsize=8.5, color=INK, linespacing=1.4)

    # height chain on the left
    zs = [Z_BOT[0], Z_BOT[1], Z_FLOOR[0], Z_FLOOR[1], Z_TOP[0], Z_TOP[1]]
    ax.plot([-20, -20], [zs[0], zs[-1]], color=DIM, lw=0.8)
    for z in zs:
        ax.plot([-27, -13], [z, z], color=DIM, lw=0.8)
    for a, b in zip(zs, zs[1:]):
        ax.text(-32, (a + b) / 2, str(b - a), ha="right", va="center", fontsize=8, color=INK)
    vdim(ax, -75, 0, H, str(H) + " long")
    hdim(ax, 0, U, -30, str(U), above=False)

    ax.text(U + 34, 330,
            "12 holes per upright, 6 on each outer face\n"
            "(48 for the frame).\n\n"
            "Same nominal heights on both outer faces,\n"
            "before stagger. Drill straight through the\n"
            "upright from the outer face, square to it.\n\n"
            "Lines show bolt height only. The position\n"
            "across the face for the top and bottom\n"
            "bolts, the hole size and the thread come\n"
            "from the Moduism profile drawing (TBC).\n\n"
            "Stagger is not decided. Bolts from the two\n"
            "outer faces would cross at the same height,\n"
            "so offset the X-face and Y-face bolts by at\n"
            "least 10 mm in height. Settle it in CAD\n"
            "before drilling.",
            va="center", fontsize=8.5, color=INK, linespacing=1.4)

    ax.legend(handles=[Patch(fc="#f4c9c4", ec="none", hatch="////", label="Joint zone, where a member butts the upright"),
                       Line2D([], [], color="#c8372d", lw=1.4, label="Bolt height"),
                       Line2D([], [], marker="o", ls="", mfc="white", mec="#c8372d", label="Bolt position (floor ring)")],
              loc="lower right", bbox_to_anchor=(1.0, 0.0), frameon=False, fontsize=8)
    ax.set_xlim(-110, 470)
    ax.set_ylim(-55, H + 30)
    frame(fig, "Upright machining: blind-joint bolt heights")
    fig.savefig(os.path.join(OUT, "upright-machining.png"), dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    elevation()
    plan()
    panel_template()
    panel_placement()
    upright_machining()
    print("Wrote 5 drawings to", OUT)
