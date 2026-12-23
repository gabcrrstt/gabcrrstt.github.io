"""Social preview image (1200x630) for links shared on LinkedIn, WhatsApp and others.
Run from the repository root: python tools/og.py  ->  assets/og.png
"""
import random
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle

OUT = Path(__file__).resolve().parents[1] / "assets" / "og.png"
BG, PANEL2, INK, MUTED = "#070b16", "#131d3d", "#eef2ff", "#a7b2d4"
TEAL, VIOLET, PINK, CORAL = "#2dd4bf", "#a78bfa", "#f472b6", "#fb8c7a"

fig = plt.figure(figsize=(12, 6.3), dpi=100)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 12)
ax.set_ylim(0, 6.3)
ax.axis("off")
ax.imshow([[i] for i in range(256)], extent=[0, 12, 0, 6.3], aspect="auto",
          cmap=LinearSegmentedColormap.from_list("bg", [PANEL2, BG]), zorder=0)
rnd = random.Random(7)
for _ in range(90):
    ax.add_patch(Circle((rnd.uniform(0, 12), rnd.uniform(0, 6.3)), rnd.uniform(0.008, 0.03),
                        color=INK, alpha=rnd.uniform(0.15, 0.6), zorder=1))
# planet with "GC"
planet = Circle((9.4, 3.15), 1.55, color=CORAL, zorder=2)
ax.add_patch(planet)
shade = Circle((10.0, 2.6), 1.45, color=PINK, alpha=0.6, zorder=3)
ax.add_patch(shade)
shade.set_clip_path(planet)
ax.add_patch(Circle((9.4, 3.15), 2.35, fill=False, ec=VIOLET, lw=1.6, alpha=0.5, zorder=2))
ax.add_patch(Circle((9.4, 3.15), 2.95, fill=False, ec=TEAL, lw=1.2, alpha=0.35, zorder=2))
ax.text(9.4, 3.15, "GC", color="white", fontsize=58, fontweight="bold", ha="center", va="center", zorder=4)
ax.text(0.7, 4.45, "Gabrielly Cristine", color=INK, fontsize=46, fontweight="bold", va="center")
ax.text(0.72, 3.55, "Software · Data · Automation · AI", color=TEAL, fontsize=21, va="center",
        family="DejaVu Sans Mono")
ax.text(0.72, 2.75, "Python · React · TypeScript · Node.js · SQL", color=MUTED, fontsize=17, va="center")
ax.text(0.72, 1.0, "gabcrrstt.github.io", color=VIOLET, fontsize=17, va="center", family="DejaVu Sans Mono")
fig.savefig(OUT, dpi=100, facecolor=BG)
print("wrote", OUT)
