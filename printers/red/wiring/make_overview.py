"""Draws overview.png: a block diagram of how Red is wired.

Drawn for this project from the owner's statements. It is not a maker's diagram
and copies none. Solid lines are connections the owner has stated, dashed lines
are not confirmed yet. Needs matplotlib only:  python3 make_overview.py
"""
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib import font_manager

names = {f.name for f in font_manager.fontManager.ttflist}
plt.rcParams["font.family"] = "Inter" if "Inter" in names else "DejaVu Sans"

INK = "#1b2630"
MAINS, V24, V48, DATA, GREY = "#E69F00", "#0072B2", "#D55E00", "#009E73", "#6b7780"
FILL = {"mains": "#fbefd2", "v24": "#dcebf5", "v48": "#f8dfd0", "data": "#d9efe8", "grey": "#eef1f3"}

fig, ax = plt.subplots(figsize=(16, 10.4), dpi=100)
ax.set_xlim(0, 160)
ax.set_ylim(0, 104)
ax.axis("off")
fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)

def box(x, y, w, h, title, sub="", kind="grey", dashed=False):
    edge = {"mains": MAINS, "v24": V24, "v48": V48, "data": DATA, "grey": GREY}[kind]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.2",
                                fc=FILL[kind], ec=edge, lw=2.2, ls="--" if dashed else "-"))
    ax.text(x + w / 2, y + h - 2.6, title, ha="center", va="top", fontsize=13.5, fontweight="bold", color=INK)
    if sub:
        ax.text(x + w / 2, y + h - 6.2, sub, ha="center", va="top", fontsize=10.8, color=INK, linespacing=1.35)

def link(pts, color, dashed=False, label=None, lpos=None):
    xs, ys = zip(*pts)
    ls = (0, (5, 3)) if dashed else "-"
    ax.plot(xs[:-1], ys[:-1], color=color, lw=2.4, ls=ls, solid_capstyle="round")
    ax.add_patch(FancyArrowPatch(pts[-2], pts[-1], arrowstyle="-|>", mutation_scale=16,
                                 color=color, lw=2.4, ls=ls, shrinkA=0, shrinkB=0))
    if label:
        lx, ly = lpos
        ax.text(lx, ly, label, fontsize=10, color=color, ha="center", va="center", fontweight="bold",
                bbox=dict(fc="white", ec="none", pad=1.2))

ax.text(2, 101, "Red wiring overview", fontsize=22, fontweight="bold", color=INK, va="top")
ax.text(2, 96, "Schematic. Solid lines are connections the owner has stated.\nDashed lines and TBC boxes are not confirmed yet.",
        fontsize=11.5, color=GREY, va="top", linespacing=1.5)

# column A
box(2, 40, 22, 16, "Mains", "230 V AC\ninlet, switch, fuse\nTBC", "mains", dashed=True)
# column B
box(33, 66, 26, 16, "LDO LCP300-24D5", "24 V (up to 11.45 A)\n+ 5 V output, unused", "v24")
box(33, 44, 26, 14, "LDO LCP 48", "48 V, 300 W\nfor the XY motors", "v48")
box(33, 22, 26, 14, "Solid-state relay", "switches the bed heater\ntype TBC", "mains")
box(33, 5, 26, 11, "Bed heater", "650 W, mains", "mains")
# column C
box(70, 84, 30, 11, "BTT 5 inch screen", "model TBC", "grey", dashed=True)
box(70, 72, 30, 10, "Raspberry Pi 4B", "host, mounted on the controller", "data")
box(70, 44, 30, 22, "LDO Leviathan v1.3", "+ extension board\n4 x TMC5160 drivers\nZ motor drivers TBC", "data")
box(70, 5, 30, 28, "Fans", "4 x 5015 bed\n1 x 4025 exhaust (make TBC)\n4 x Sunon MagLev, bay\n4 x driver cooling\n1 x controller MCU", "grey", dashed=True)
# column D
box(114, 68, 44, 14, "7 thermistors + ADXL", "4 motors, bed, chamber, hotend\nports and accelerometer TBC", "grey", dashed=True)
box(114, 49, 44, 14, "4 x Kraken V3 motors", "X, Y, X1, Y1\nall pointing up", "v48")
box(114, 30, 44, 12, "BTT EBB36 v1.2", "toolboard on CAN", "data")
box(114, 5, 44, 20, "Toolhead (undecided)", "Triangle Labs CHC XL hotend\nSherpa Mini extruder (TBC)\nEco Turbo part-cooling blower", "grey", dashed=True)

# mains
link([(24, 52), (28, 52), (28, 74), (33, 74)], MAINS)
link([(28, 52), (28, 51), (33, 51)], MAINS)
link([(28, 51), (28, 30), (33, 30)], MAINS)
link([(46, 22), (46, 16)], MAINS)
# 24 V
link([(59, 76), (65, 76), (65, 58), (70, 58)], V24, label="24 V", lpos=(65, 67))
# 48 V
link([(59, 51), (70, 51)], V48, label="48 V", lpos=(64.5, 53.4))
# SSR control (not stated)
link([(70, 47.5), (63, 47.5), (63, 30), (59, 30)], DATA, dashed=True, label="control, header TBC", lpos=(63, 38.5))
# Pi USB
link([(85, 72), (85, 66)], DATA, label="USB", lpos=(89, 69))
# screen (not stated)
link([(85, 84), (85, 82)], DATA, dashed=True, label="TBC", lpos=(90, 83))
# motors
link([(100, 57), (114, 57)], V48, label="motor wiring", lpos=(107, 54.8))
# CAN
link([(100, 52), (106, 52), (106, 36), (114, 36)], DATA, label="CAN", lpos=(106, 44))
# toolboard to toolhead
link([(136, 30), (136, 25)], DATA, dashed=True, label="heater, fans, extruder: TBC", lpos=(150, 27.5))
# fans (not stated)
link([(85, 44), (85, 33)], DATA, dashed=True, label="fan headers TBC", lpos=(85, 38.5))
# sensors (not stated)
link([(100, 62), (107, 62), (107, 75), (114, 75)], DATA, dashed=True, label="TBC", lpos=(107, 68.5))

# legend
lx, ly = 3, 84
ax.text(lx, ly, "Line colours", fontsize=11, fontweight="bold", color=INK, va="center")
for i, (c, t) in enumerate([(MAINS, "mains"), (V24, "24 V"), (V48, "48 V"), (DATA, "signal / data")]):
    y = ly - 3.6 * (i + 1)
    ax.plot([lx, lx + 5], [y, y], color=c, lw=3)
    ax.text(lx + 7, y, t, fontsize=10.5, color=INK, va="center")
ax.text(2, 1.2, "Drawn for this project from the owner's statements, 2026-12-19. Not a maker's diagram. "
        "Check every connection against the maker's current manual before wiring.", fontsize=9.5, color=GREY, va="center")

out = pathlib.Path(__file__).with_name("overview.png")
fig.savefig(out, dpi=100, facecolor="white")
print("wrote", out)
