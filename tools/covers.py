"""Cover images for the project cards, in the site's palette.

Run from the repository root:  python tools/covers.py
Writes assets/covers/*.png (1200x600). The words on the covers are kept to
technical names and numbers so they read the same in Portuguese and English.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle, FancyBboxPatch
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "covers"
SRC = Path(__file__).resolve().parent / "src"
OUT.mkdir(parents=True, exist_ok=True)

BG, BG2, PANEL, PANEL2 = "#070b16", "#0b1120", "#101830", "#131d3d"
INK, MUTED, FAINT = "#eef2ff", "#a7b2d4", "#7785ad"
TEAL, VIOLET, CORAL, AMBER, PINK = "#2dd4bf", "#a78bfa", "#fb8c7a", "#f5c069", "#f472b6"
LINE = (167 / 255, 178 / 255, 212 / 255, 0.25)
W, H, DPI = 12, 6, 100
SANS = "DejaVu Sans"
MONO = "DejaVu Sans Mono"


def canvas(seed):
    fig = plt.figure(figsize=(W, H), dpi=DPI)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")
    grad = LinearSegmentedColormap.from_list("bg", [PANEL2, BG])
    ax.imshow([[i] for i in range(256)], extent=[0, W, 0, H], aspect="auto", cmap=grad, zorder=0)
    # a few stars, placed from a fixed seed so the covers do not change between runs
    import random

    rnd = random.Random(seed)
    for _ in range(70):
        ax.add_patch(Circle((rnd.uniform(0, W), rnd.uniform(0, H)), rnd.uniform(0.008, 0.03),
                            color=INK, alpha=rnd.uniform(0.15, 0.6), zorder=1))
    return fig, ax


def box(ax, x, y, w, h, title, sub="", color=TEAL, title_size=17):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.22",
                                fc=PANEL, ec=color, lw=2, zorder=3))
    ty = y + h / 2 + (0.17 if sub else 0)
    ax.text(x + w / 2, ty, title, color=INK, fontsize=title_size, family=SANS,
            fontweight="bold", ha="center", va="center", zorder=4)
    if sub:
        ax.text(x + w / 2, y + h / 2 - 0.25, sub, color=MUTED, fontsize=11.5, family=MONO,
                ha="center", va="center", zorder=4)


def arrow(ax, x0, y0, x1, y1, color=VIOLET):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=2,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=2.4, mutation_scale=20))


def stat(ax, x, y, value, label, color=TEAL):
    ax.text(x, y, value, color=color, fontsize=34, family=SANS, fontweight="bold", va="center")
    ax.text(x, y - 0.55, label, color=MUTED, fontsize=13, family=MONO, va="center")


def save(fig, name):
    fig.savefig(OUT / name, dpi=DPI, facecolor=BG)
    plt.close(fig)
    print("wrote", OUT / name)


# 1. Wildfire forecasting: the thesis chart in a frame, with the model's numbers
fig, ax = canvas(1)
stat(ax, 0.6, 4.6, "R² 0.788", "Random Forest")
stat(ax, 0.6, 3.2, "112.9", "MAE / day", color=CORAL)
stat(ax, 0.6, 1.8, "2015–2025", "INPE · Porto Velho", color=AMBER)
ax.add_patch(FancyBboxPatch((4.6, 0.55), 6.9, 4.9, boxstyle="round,pad=0,rounding_size=0.25",
                            fc="white", ec="none", zorder=3))
chart = Image.open(SRC / "tcc_real.png").convert("RGB")
inner = fig.add_axes([4.75 / W, 0.7 / H, 6.6 / W, 4.6 / H])
inner.imshow(chart)
inner.set_aspect("auto")
inner.axis("off")
save(fig, "queimadas.png")

# 2. PIBIC: mean accuracy of the 9 segmentation methods (Table 1 of the final report)
methods = ["FastGrowCut1", "FastGrowCut2", "FastCleverSeg1", "FastCleverSeg2", "CleverSeg1",
           "CleverSeg2", "BGrowth1", "BGrowth2", "GrowCut2"]
acc = [80.05, 86.58, 84.14, 87.52, 84.74, 87.62, 82.64, 87.12, 85.59]
fig, ax = canvas(2)
stat(ax, 0.6, 4.6, "87.5%", "FastCleverSeg2", color=PINK)
stat(ax, 0.6, 3.2, "0.039 s", "run time", color=TEAL)
stat(ax, 0.6, 1.8, "9", "methods · MRI", color=VIOLET)
bars = fig.add_axes([6.2 / W, 0.55 / H, 5.3 / W, 4.85 / H])
bars.set_facecolor("none")
order = sorted(range(len(acc)), key=lambda i: acc[i])
bars.barh([methods[i] for i in order], [acc[i] for i in order],
          color=[PINK if methods[i] == "FastCleverSeg2" else VIOLET for i in order],
          alpha=1, height=0.68, zorder=3)
for j, i in enumerate(order):
    bars.text(acc[i] + 0.15, j, f"{acc[i]:.1f}", va="center", fontsize=10.5, color=INK, family=MONO)
bars.set_xlim(78, 89.5)
bars.tick_params(colors=MUTED, labelsize=10.5)
bars.set_title("accuracy (%)", color=MUTED, fontsize=12, family=MONO, loc="left")
for side in ("top", "right"):
    bars.spines[side].set_visible(False)
for side in ("left", "bottom"):
    bars.spines[side].set_color(LINE)
save(fig, "imagens-medicas.png")

# 3. Public data automation: CNPJ -> bots -> portals -> PDFs, watched by OpenObserve
fig, ax = canvas(3)
box(ax, 0.5, 2.5, 2.2, 1.1, "CNPJ", "input")
box(ax, 3.4, 2.5, 2.4, 1.1, "Bots", "Python · Node", color=VIOLET)
box(ax, 6.5, 3.6, 2.4, 1.1, "Prefeituras", "CND", color=PINK, title_size=15)
box(ax, 6.5, 1.4, 2.4, 1.1, "Receita", "e-CAC", color=PINK, title_size=15)
box(ax, 9.6, 2.5, 1.9, 1.1, "PDF", "results", color=AMBER)
arrow(ax, 2.7, 3.05, 3.4, 3.05)
arrow(ax, 5.8, 3.25, 6.5, 4.1)
arrow(ax, 5.8, 2.85, 6.5, 2.0)
arrow(ax, 8.9, 4.1, 9.6, 3.25)
arrow(ax, 8.9, 2.0, 9.6, 2.85)
ax.add_patch(FancyBboxPatch((3.4, 0.35), 5.5, 0.7, boxstyle="round,pad=0,rounding_size=0.2",
                            fc=PANEL2, ec=TEAL, lw=1.5, ls="--", zorder=3))
ax.text(6.15, 0.7, "logs  →  OpenObserve", color=TEAL, fontsize=14, family=MONO,
        ha="center", va="center", zorder=4)
arrow(ax, 4.6, 2.5, 4.6, 1.05, color=TEAL)
ax.text(0.5, 5.2, "Docker · CI/CD", color=FAINT, fontsize=13, family=MONO)
save(fig, "automacoes.png")

# 4. DTI Frotas: a web system built from scratch that replaced paper work
# (illustration; the dashboard bars are decorative, not real numbers)
fig, ax = canvas(4)
# before: paper forms, crossed out
for k in range(3):
    ax.add_patch(FancyBboxPatch((0.55 + k * 0.18, 2.35 - k * 0.18), 1.5, 1.9,
                                boxstyle="round,pad=0,rounding_size=0.08",
                                fc=PANEL2, ec=FAINT, lw=1.5, zorder=3 + k))
for k in range(4):
    ax.plot([1.1, 2.0], [3.75 - k * 0.32, 3.75 - k * 0.32], color=FAINT, lw=2,
            zorder=7, solid_capstyle="round")
ax.plot([0.5, 2.6], [1.9, 4.4], color=CORAL, lw=4, zorder=8, solid_capstyle="round")
ax.text(1.55, 1.45, "manual", color=CORAL, fontsize=13, family=MONO, ha="center")
arrow(ax, 2.8, 3.1, 3.5, 3.1, color=CORAL)
# after: frontend <-> API <-> databases
box(ax, 3.6, 3.75, 2.7, 1.15, "React", "TypeScript", color=TEAL)
box(ax, 3.6, 1.3, 2.7, 1.15, "Node.js", "TypeScript", color=VIOLET)
ax.annotate("", xy=(4.95, 2.45), xytext=(4.95, 3.75), zorder=2,
            arrowprops=dict(arrowstyle="<|-|>", color=PINK, lw=2.4, mutation_scale=18))
ax.text(5.15, 3.1, "REST API", color=PINK, fontsize=12, family=MONO, va="center")
box(ax, 3.6, 0.2, 2.7, 0.8, "PostgreSQL · MySQL", color=TEAL, title_size=12.5)
ax.plot([4.95, 4.95], [1.3, 1.0], color=TEAL, lw=2.4, zorder=2)
arrow(ax, 6.3, 4.3, 7.1, 4.3, color=TEAL)
# dashboards panel
ax.add_patch(FancyBboxPatch((7.1, 0.8), 4.4, 4.6, boxstyle="round,pad=0,rounding_size=0.25",
                            fc=PANEL, ec=AMBER, lw=2, zorder=3))
ax.text(7.45, 5.0, "dashboards", color=AMBER, fontsize=15, family=SANS, fontweight="bold",
        va="center", zorder=4)
for k, h in enumerate([1.2, 2.0, 1.6, 2.6, 2.2, 3.0]):
    ax.add_patch(FancyBboxPatch((7.55 + k * 0.55, 1.2), 0.36, h * 0.85,
                                boxstyle="round,pad=0,rounding_size=0.06",
                                fc=AMBER if k % 2 else CORAL, ec="none", alpha=0.9, zorder=4))
ax.text(9.3, 4.45, "fuel · requests · usage", color=MUTED, fontsize=11.5, family=MONO,
        ha="center", zorder=4)
ax.text(0.5, 5.25, "UNIR · campi", color=FAINT, fontsize=13, family=MONO)
save(fig, "dti-frotas.png")

# 5. SIP2 server: RFID reader -> Python SIP2 server -> SIGAA
fig, ax = canvas(5)
box(ax, 0.6, 2.4, 2.8, 1.3, "RFID", "reader", color=CORAL)
box(ax, 4.6, 2.2, 2.9, 1.7, "SIP2", "Python server", color=TEAL, title_size=22)
box(ax, 8.7, 2.4, 2.7, 1.3, "SIGAA", "UNIR", color=VIOLET)
arrow(ax, 3.4, 3.05, 4.6, 3.05)
arrow(ax, 7.5, 3.05, 8.7, 3.05)
arrow(ax, 8.7, 2.75, 7.5, 2.75, color=PINK)
ax.text(6.05, 4.6, "request  ⇄  response", color=MUTED, fontsize=13, family=MONO, ha="center")
ax.text(6.05, 1.3, "library ⇄ academic system", color=FAINT, fontsize=12.5, family=MONO, ha="center")
save(fig, "sip2.png")

# 6. PALOMAKOBA: the Android stack, with the layers this project touched
fig, ax = canvas(6)
layers = [("Apps", FAINT), ("Android Framework · Java", TEAL), ("AOSP", VIOLET), ("Linux kernel", FAINT)]
for k, (name, color) in enumerate(layers):
    y = 4.3 - k * 1.15
    ax.add_patch(FancyBboxPatch((3.0, y), 6.0, 0.9, boxstyle="round,pad=0,rounding_size=0.2",
                                fc=PANEL if color == FAINT else PANEL2, ec=color, lw=2, zorder=3,
                                alpha=0.75 if color == FAINT else 1))
    ax.text(6.0, y + 0.45, name, color=INK if color != FAINT else MUTED, fontsize=16,
            family=SANS, fontweight="bold" if color != FAINT else "normal",
            ha="center", va="center", zorder=4)
ax.text(0.6, 5.2, "Android", color=TEAL, fontsize=15, family=MONO)
save(fig, "palomakoba.png")
