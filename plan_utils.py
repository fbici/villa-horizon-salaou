# -*- coding: utf-8 -*-
"""Utilitaires de dessin architectural pour les plans VILLA HORIZON."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Arc, FancyArrowPatch, Polygon
from matplotlib.lines import Line2D

WALL   = "#3A3A3A"
ROOM   = "#FBF7EE"
EDGE   = "#8F8F8F"
INK    = "#333333"

def wall(ax, x1, y1, x2, y2, lw=5.5, color=WALL, z=5):
    ax.add_line(Line2D([x1, x2], [y1, y2], lw=lw, color=color,
                       solid_capstyle="butt", zorder=z))

def rect(ax, x, y, w, h, fc=ROOM, ec=EDGE, lw=0.9, hatch=None, z=1, ls="-", alpha=1.0):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw, hatch=hatch,
                           zorder=z, linestyle=ls, alpha=alpha))

def label(ax, x, y, t, fs=7.5, c=INK, bold=False, rot=0, ha="center", va="center",
          z=9, style="normal", alpha=1.0):
    ax.text(x, y, t, fontsize=fs, color=c, fontweight=("bold" if bold else "normal"),
            rotation=rot, ha=ha, va=va, zorder=z, style=style, alpha=alpha)

def room_name(ax, x, y, t, area=None, fs=8.2, c="#222222", rot=0, z=9):
    label(ax, x, y, t, fs=fs, c=c, bold=True, rot=rot, z=z)
    if area:
        label(ax, x, y - 0.8, area, fs=6.2, c="#777777", z=z)

def dim(ax, x1, y1, x2, y2, t, off=0.9, rot=0, c="#8A8A8A", fs=6.4, side=1, z=9):
    dx = x2 - x1; dy = y2 - y1
    L = np.hypot(dx, dy); ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    mx, my = (x1 + x2) / 2 + nx * off * side, (y1 + y2) / 2 + ny * off * side
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="<->", color=c, lw=0.7, shrinkA=0, shrinkB=0), zorder=z)
    ax.text(mx, my, t, ha="center", va="center", fontsize=fs, color=c, rotation=rot, zorder=z)

def door(ax, x, y, w=1.0, ang=0, color="#4A4A4A"):
    """Porte: charniere en (x,y), vantail longueur w, direction ang (deg, 0=est, CCW)."""
    x2 = x + w * np.cos(np.radians(ang))
    y2 = y + w * np.sin(np.radians(ang))
    ax.add_line(Line2D([x, x2], [y, y2], lw=1.4, color=color, zorder=7))
    ax.add_patch(Arc((x, y), 2 * w, 2 * w, angle=ang, theta1=0, theta2=90,
                     color="#8A8A8A", lw=0.6, zorder=7))

def door_double(ax, x, y, w=1.0, ang=0):
    """Double porte: deux vantaux en eventail."""
    x2 = x + w * np.cos(np.radians(ang)); y2 = y + w * np.sin(np.radians(ang))
    hx1 = x + 0.35 * np.cos(np.radians(ang + 90)); hy1 = y + 0.35 * np.sin(np.radians(ang + 90))
    hx2 = x + 0.35 * np.cos(np.radians(ang - 90)); hy2 = y + 0.35 * np.sin(np.radians(ang - 90))
    ax.add_line(Line2D([hx1, x2], [hy1, y2], lw=1.4, color="#4A4A4A", zorder=7))
    ax.add_line(Line2D([hx2, x2], [hy2, y2], lw=1.4, color="#4A4A4A", zorder=7))
    ax.add_patch(Arc((hx1, hy1), 2 * w, 2 * w, angle=ang + 90, theta1=0, theta2=90,
                     color="#8A8A8A", lw=0.6, zorder=7))
    ax.add_patch(Arc((hx2, hy2), 2 * w, 2 * w, angle=ang - 90, theta1=0, theta2=90,
                     color="#8A8A8A", lw=0.6, zorder=7))

def window(ax, x1, y1, x2, y2, wd=0.13):
    p1 = np.array([x1, y1]); p2 = np.array([x2, y2])
    d = p2 - p1; L = np.hypot(*d); u = d / L; n = np.array([-u[1], u[0]])
    ax.add_line(Line2D([x1, x2], [y1, y2], color="#FFFFFF", lw=3.4, zorder=6))
    for s in (wd, -wd):
        ax.add_line(Line2D([x1 + n[0] * s, x2 + n[0] * s], [y1 + n[1] * s, y2 + n[1] * s],
                           color="#8F9AA5", lw=1.1, zorder=7))
    for p in (p1, p2):
        ax.add_line(Line2D([p[0] - n[0] * wd, p[0] + n[0] * wd],
                           [p[1] - n[1] * wd, p[1] + n[1] * wd], color="#8F9AA5", lw=1.1, zorder=7))

def glass(ax, x1, y1, x2, y2, wd=0.17, c="#5E8FB0"):
    """Baie vitree toute hauteur (plan)."""
    p1 = np.array([x1, y1]); p2 = np.array([x2, y2])
    d = p2 - p1; L = np.hypot(*d); u = d / L; n = np.array([-u[1], u[0]])
    for s in (wd, -wd):
        ax.add_line(Line2D([x1 + n[0] * s, x2 + n[0] * s], [y1 + n[1] * s, y2 + n[1] * s],
                           color=c, lw=1.2, zorder=7))
    ax.add_line(Line2D([x1, x2], [y1, y2], color="#E8F1F7", lw=2.2, zorder=6))
    for p in (p1, p2):
        ax.add_line(Line2D([p[0] - n[0] * wd, p[0] + n[0] * wd],
                           [p[1] - n[1] * wd, p[1] + n[1] * wd], color=c, lw=1.2, zorder=7))
    for k in np.linspace(0.18, 0.82, 5):
        q = p1 + (p2 - p1) * k
        ax.add_line(Line2D([q[0] - n[0] * wd, q[0] + n[0] * wd],
                           [q[1] - n[1] * wd, q[1] + n[1] * wd], color=c, lw=0.7, zorder=7))

def stair(ax, x, y, w, h, n=13, up="N", t="ESCALIER", fs=5.8, z=6):
    """Escalier droit."""
    for i in range(n + 1):
        k = y + h * i / n
        if up in ("N", "S"):
            ax.add_line(Line2D([x, x + w], [k, k], lw=0.8, color="#6A6A6A", zorder=z))
        else:
            ax.add_line(Line2D([k, k], [y, y + h], lw=0.8, color="#6A6A6A", zorder=z))
    cx, cy = x + w / 2, y + h / 2
    if up == "N":
        ax.add_patch(FancyArrowPatch((cx, y + 0.25 * h), (cx, y + 0.8 * h),
                     arrowstyle="-|>", mutation_scale=12, color="#333333", lw=1.2, zorder=z + 1))
        label(ax, cx + 0.55, cy, "MONTE", fs=fs, rot=90, c="#444444", z=z + 1)
    elif up == "S":
        ax.add_patch(FancyArrowPatch((cx, y + 0.75 * h), (cx, y + 0.2 * h),
                     arrowstyle="-|>", mutation_scale=12, color="#333333", lw=1.2, zorder=z + 1))
        label(ax, cx + 0.55, cy, "MONTE", fs=fs, rot=90, c="#444444", z=z + 1)
    elif up == "E":
        ax.add_patch(FancyArrowPatch((x + 0.25 * w, cy), (x + 0.8 * w, cy),
                     arrowstyle="-|>", mutation_scale=12, color="#333333", lw=1.2, zorder=z + 1))
        label(ax, cx, cy + 0.55, "MONTE", fs=fs, c="#444444", z=z + 1)
    elif up == "W":
        ax.add_patch(FancyArrowPatch((x + 0.75 * w, cy), (x + 0.2 * w, cy),
                     arrowstyle="-|>", mutation_scale=12, color="#333333", lw=1.2, zorder=z + 1))
        label(ax, cx, cy + 0.55, "MONTE", fs=fs, c="#444444", z=z + 1)
    label(ax, cx, cy, t, fs=fs, c="#555555", z=z + 1)

def stair_u(ax, x, y, w, h, up="N", t="ESCALIER", fs=5.6):
    """Escalier en U (2 volees + palier)."""
    for i in range(8):
        k = y + h * i / 8
        ax.add_line(Line2D([x, x + w], [k, k], lw=0.8, color="#6A6A6A", zorder=6))
    ax.add_patch(Rectangle((x + w * 0.5, y + h * 0.5), w * 0.5, h * 0.5,
                           fc="#F4EFE3", ec="#8F8F8F", lw=0.8, zorder=5))
    for i in range(4):
        k = y + h * 0.5 + (h * 0.5) * i / 4
        ax.add_line(Line2D([x, x + w * 0.5], [k, k], lw=0.8, color="#6A6A6A", zorder=6))
    ax.add_line(Line2D([x, x], [y, y + h], lw=1.0, color="#555555", zorder=6))
    ax.add_line(Line2D([x, x + w * 0.5], [y + h, y + h], lw=1.0, color="#555555", zorder=6))
    ax.add_line(Line2D([x, x + w], [y, y], lw=1.0, color="#555555", zorder=6))
    if up == "N":
        ax.add_patch(FancyArrowPatch((x + w * 0.25, y + 0.65 * h), (x + w * 0.25, y + 0.9 * h),
                     arrowstyle="-|>", mutation_scale=12, color="#333333", lw=1.2, zorder=7))
    else:
        ax.add_patch(FancyArrowPatch((x + w * 0.25, y + 0.35 * h), (x + w * 0.25, y + 0.1 * h),
                     arrowstyle="-|>", mutation_scale=12, color="#333333", lw=1.2, zorder=7))
    label(ax, x + w * 0.25, y + h * 0.5, t, fs=fs, rot=90, c="#555555", z=7)

def _rot_patch(ax, patch, x, y, w, l, rot):
    import matplotlib.transforms as mtransforms
    t = mtransforms.Affine2D().rotate_deg_around(x + w / 2, y + l / 2, rot) + ax.transData
    patch.set_transform(t)
    ax.add_patch(patch)

def toilet_fixture(ax, x, y, w=0.5, l=0.7, rot=0, c="#7A8A94"):
    _rot_patch(ax, Rectangle((x, y), w, l, fc="none", ec=c, lw=1.0, zorder=8), x, y, w, l, rot)
    _rot_patch(ax, Rectangle((x + w / 2 - 0.06, y + l - 0.16), 0.12, 0.16, fc=c, ec="none",
                             zorder=8), x, y, w, l, rot)
    c1 = Circle((x + w / 2, y + l * 0.18), 0.09, fc="none", ec=c, lw=0.8, zorder=8)
    _rot_patch(ax, c1, x, y, w, l, rot)

def lavabo(ax, x, y, w=0.6, l=0.45, rot=0):
    _rot_patch(ax, Rectangle((x, y), w, l, fc="#FFFFFF", ec="#7A8A94", lw=1.0, zorder=8),
               x, y, w, l, rot)
    c = Circle((x + w / 2, y + l * 0.4), 0.07, fc="#7A8A94", ec="none", zorder=9)
    _rot_patch(ax, c, x, y, w, l, rot)

def vanity_double(ax, x, y, w=1.9, l=0.55, rot=0):
    _rot_patch(ax, Rectangle((x, y), w, l, fc="#FFFFFF", ec="#7A8A94", lw=1.0, zorder=8),
               x, y, w, l, rot)
    for fx in (0.28, 0.72):
        c = Circle((x + w * fx, y + l * 0.4), 0.07, fc="#7A8A94", ec="none", zorder=9)
        _rot_patch(ax, c, x, y, w, l, rot)

def shower(ax, x, y, w=1.2, l=1.2):
    rect(ax, x, y, w, l, fc="#FFFFFF", ec="#6E96B5", lw=1.0, z=7)
    for i in range(4):
        ax.add_line(Line2D([x + 0.15 + i * 0.3, x + 0.45 + i * 0.3], [y + 0.12, y + l - 0.12],
                           lw=0.6, color="#A8C4D8", zorder=8))
    ax.add_patch(Circle((x + w - 0.18, y + l - 0.18), 0.05, fc="#6E96B5", ec="none", zorder=8))

def bathtub(ax, x, y, w=1.9, l=0.85):
    ax.add_patch(Rectangle((x, y), w, l, fc="#FFFFFF", ec="#7A8A94", lw=1.1, zorder=8))
    ax.add_patch(Rectangle((x + 0.12, y + 0.12), w - 0.24, l - 0.24, fc="none",
                           ec="#B8C6CE", lw=0.7, zorder=8))

def bed(ax, x, y, w=1.8, l=2.1, rot=0):
    _rot_patch(ax, Rectangle((x, y), w, l, fc="#EFE7D8", ec="#B9A98C", lw=0.9, zorder=7),
               x, y, w, l, rot)
    _rot_patch(ax, Rectangle((x + w - 0.42, y + 0.1), 0.34, l - 0.2, fc="#FFFFFF", ec="none",
                             zorder=8), x, y, w, l, rot)

def sofa(ax, x, y, w=2.2, l=0.9, rot=0):
    _rot_patch(ax, Rectangle((x, y), w, l, fc="#D9CBB2", ec="#A6957A", lw=0.8, zorder=7),
               x, y, w, l, rot)
    _rot_patch(ax, Rectangle((x, y), w, l * 0.45, fc="#C9B797", ec="none", zorder=8),
               x, y, w, l, rot)

def table_rect(ax, x, y, w=2.4, l=1.2, rot=0, chairs=6):
    _rot_patch(ax, Rectangle((x, y), w, l, fc="#E8DFCC", ec="#A6957A", lw=0.9, zorder=7),
               x, y, w, l, rot)
    for i in range(chairs):
        fx = (i + 0.5) / chairs
        ch = Rectangle((x + w * fx - 0.17, y + l + 0.05), 0.34, 0.34, fc="#FFFFFF",
                       ec="#A6957A", lw=0.6, zorder=7)
        _rot_patch(ax, ch, x, y, w, l, rot)

def island_kitchen(ax, x, y, w=3.2, l=1.3):
    rect(ax, x, y, w, l, fc="#FFFFFF", ec="#8F8F8F", lw=1.1, z=7)
    rect(ax, x + 0.12, y + 0.12, w - 0.24, l - 0.24, fc="#EFE9DB", ec="none", z=7)
    label(ax, x + w / 2, y + l / 2, "ILOT", fs=5.6, c="#8A7B5C", bold=True, z=8)

def counter(ax, x, y, w, l, rot=0):
    _rot_patch(ax, Rectangle((x, y), w, l, fc="#F0EAE0", ec="#8F8F8F", lw=0.9, zorder=7),
               x, y, w, l, rot)

def wardrobe(ax, x, y, w, l, rot=0):
    _rot_patch(ax, Rectangle((x, y), w, l, fc="#E4DCC8", ec="#A6957A", lw=0.8, zorder=7),
               x, y, w, l, rot)
    import matplotlib.transforms as mtransforms
    t = mtransforms.Affine2D().rotate_deg_around(x + w / 2, y + l / 2, rot) + ax.transData
    for k in np.linspace(0.25, 0.75, 3):
        xr = x + w * k
        ln = Line2D([xr, xr], [y + 0.12, y + l - 0.12], lw=0.5, color="#A6957A", zorder=8,
                    transform=t)
        ax.add_line(ln)

def elevator(ax, x, y, w=1.3, h=1.6):
    rect(ax, x, y, w, h, fc="#F4EFE3", ec="#5A5A5A", lw=1.0, z=7)
    ax.add_line(Line2D([x + 0.14, x + w - 0.14], [y + 0.14, y + h - 0.14], lw=0.7,
                       color="#8A8A8A", zorder=8))
    ax.add_line(Line2D([x + 0.14, x + w - 0.14], [y + h - 0.14, y + 0.14], lw=0.7,
                       color="#8A8A8A", zorder=8))
    label(ax, x + w / 2, y + h / 2, "ASCENSEUR", fs=5.0, c="#555555", z=9)

def parking_spot(ax, x, y, w=2.6, l=5.4, rot=0):
    _rot_patch(ax, Rectangle((x, y), w, l, fc="none", ec="#7A7A7A", lw=0.7, zorder=6),
               x, y, w, l, rot)
    ax.add_line(Line2D([x + w / 2, x + w / 2], [y, y + l * 0.55], lw=0.5,
                       color="#9A9A9A", zorder=6, ls=(0, (3, 2))))

def north(ax, x, y, s=0.9):
    ax.add_patch(FancyArrowPatch((x, y - s), (x, y + s), arrowstyle="-|>",
                 mutation_scale=16, color="#222222", lw=1.6, zorder=20))
    label(ax, x, y - s - 0.35, "N", fs=9, bold=True, z=20)

def title_block(ax, x, y, w, h, plan_name, scale, note=""):
    rect(ax, x, y, w, h, fc="#FFFFFF", ec="#555555", lw=1.3, z=15)
    label(ax, x + w / 2, y + h - 1.05, "VILLA HORIZON - DOMAINE PRIVE CONTEMPORAIN",
          fs=9.8, bold=True, c="#1B1B1B", z=16)
    label(ax, x + w / 2, y + h - 2.3, plan_name, fs=8.8, c="#333333", bold=True, z=16)
    label(ax, x + w / 2, y + h - 3.55, scale + "   |   " + note, fs=6.8, c="#666666", z=16)
    label(ax, x + w / 2, y + h - 4.6, "Abomey-Calavi, Benin - conception conceptuelle",
          fs=6.2, c="#888888", style="italic", z=16)
