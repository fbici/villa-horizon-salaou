# -*- coding: utf-8 -*-
"""
VILLA HORIZON - Planche 06/06 - MAQUETTE 3D ISOMETRIQUE DU DOMAINE
Vue aerienne sud-ouest - coherente avec les plans 2D (memes cotes)
"""
# Chemin portable : les fichiers sont generes dans le dossier du script
import os
_BASE = os.path.dirname(os.path.abspath(__file__))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon as MplPoly, FancyArrowPatch
from matplotlib.lines import Line2D

plt.rcParams["font.family"] = "DejaVu Sans"

C = np.cos(np.radians(30)); S = np.sin(np.radians(30))

def P(x, y, z):
    return ((x - y) * C, (x + y) * S + z)

polys = []

def add_poly(pts3d, fc, ec="none", lw=0.6, alpha=1.0, zoff=0.0):
    pts2d = [P(*p) for p in pts3d]
    cx = np.mean([p[0] for p in pts3d]); cy = np.mean([p[1] for p in pts3d])
    cz = np.mean([p[2] for p in pts3d])
    key = -((cx + cy) - cz * 0.5) + zoff
    polys.append((key, MplPoly(pts2d, closed=True, fc=fc, ec=ec, lw=lw, alpha=alpha)))

def add_line(p1, p2, color, lw=1.0, zoff=0.0):
    a, b = P(*p1), P(*p2)
    cx = (p1[0] + p2[0]) / 2; cy = (p1[1] + p2[1]) / 2; cz = (p1[2] + p2[2]) / 2
    key = -((cx + cy) - cz * 0.5) + zoff
    polys.append((key, Line2D([a[0], b[0]], [a[1], b[1]], color=color, lw=lw,
                              solid_capstyle="round")))

def circle_pts(cx, cy, r, n=36):
    return [(cx + r * np.cos(2 * np.pi * i / n), cy + r * np.sin(2 * np.pi * i / n))
            for i in range(n)]

def box(x0, y0, x1, y1, z0, z1, fc_top, fc_side, ec="#55524E", lw=0.7, alpha=1.0,
        zoff=0.0, north=False, east=False):
    add_poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], fc_top, ec, lw, alpha, zoff)
    add_poly([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], fc_side, ec, lw, alpha, zoff)
    add_poly([(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], fc_side, ec, lw, alpha, zoff)
    if north:
        add_poly([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], fc_side, ec, lw, alpha, zoff)
    if east:
        add_poly([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], fc_side, ec, lw, alpha, zoff)

def win_y(x0, x1, y, z0, z1, fc="#A9CCE8", ec="#7FA0C0", lw=0.5, zoff=0.02):
    add_poly([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], fc, ec, lw, 1.0, zoff)

def win_x(x, y0, y1, z0, z1, fc="#A9CCE8", ec="#7FA0C0", lw=0.5, zoff=0.02):
    add_poly([(x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1)], fc, ec, lw, 1.0, zoff)

def gable(x0, y0, x1, y1, z0, z1, zh, fc, ec="#55524E", lw=0.7):
    box(x0, y0, x1, y1, z0, z1, fc, fc, ec, lw)
    xm = (x0 + x1) / 2
    add_poly([(x0, y0, z1), (xm, y0, zh), (xm, y1, zh), (x0, y1, z1)], fc, ec, lw)
    add_poly([(xm, y0, zh), (x1, y0, z1), (x1, y1, z1), (xm, y1, zh)], fc, ec, lw)
    add_poly([(x0, y0, z1), (xm, y0, zh), (x1, y0, z1)], "#F3EDE0", ec, lw, 1.0, 0.03)
    add_poly([(x0, y1, z1), (xm, y1, zh), (x1, y1, z1)], "#F3EDE0", ec, lw, 1.0, 0.03)

def tree(x, y, r=2.2, h=5.0, dark=False, palm=False, zoff=0.0):
    col = "#4E7F43" if not dark else "#3E6B34"
    add_poly([(x - r * 0.4, y, 0.02), (x + r * 0.4, y, 0.02), (x + r * 0.2, y + r * 0.15, 0.02),
              (x - r * 0.2, y + r * 0.15, 0.02)], "#2E4A26", "none", 0, 0.30, zoff)
    if palm:
        add_line((x, y, 0), (x, y, 3.2), "#8A6A4C", 2.0, zoff + 0.002)
        for ang in np.arange(-45, 46, 22.5):
            xe = x + 1.8 * np.cos(np.radians(ang + 25))
            ye = y + 1.8 * np.sin(np.radians(ang + 25)) * 0.5
            add_poly([(x, y, 3.2), (xe, ye, 2.55), (xe * 1.03, ye * 1.03, 2.85)], "#4E8A57",
                     "none", 0.8, 1.0, zoff + 0.003)
        return
    add_line((x, y, 0), (x, y, h * 0.45), "#6E5238", 1.6, zoff + 0.002)
    for dx, dy, rr in ((-r * 0.3, 0, r * 0.62), (r * 0.28, 0, r * 0.55), (0, 0.12, r * 0.5)):
        add_poly([(x + dx - rr, y + dy, h * 0.55), (x + dx + rr, y + dy, h * 0.55),
                  (x + dx, y + dy + rr * 1.5, h * 0.55)], col, "none", 0.6, 1.0, zoff + 0.004)

def paved(pts, color="#C9C3B8", ec="#8F8980"):
    add_poly([(x, y, 0.06) for x, y in pts], color, ec, 0.6, 1.0, 0.001)

# ============================ SOL ============================
add_poly([(0, 0, 0), (130, 0, 0), (130, 100, 0), (0, 100, 0)], "#CDE3BC", "none")
add_poly([(-6, 0, 0.02), (136, 0, 0.02), (136, -6, 0.02), (-6, -6, 0.02)], "#B9B5AB", "none")

# ============================ CLOTURE + ENTREE ============================
for xx in np.arange(6.5, 123.5, 12):
    add_line((xx, 0, 0), (xx, 0, 1.7), "#4A4A4A", 1.0, 0.01)
    add_line((xx, 100, 0), (xx, 100, 1.7), "#4A4A4A", 1.0, 0.01)
for yy in np.arange(6.5, 93.5, 12):
    add_line((0, yy, 0), (0, yy, 1.7), "#4A4A4A", 1.0, 0.01)
    add_line((130, yy, 0), (130, yy, 1.7), "#4A4A4A", 1.0, 0.01)
box(34.4, -0.2, 35.2, 1.0, 0, 2.6, "#5A5A5A", "#5A5A5A", "#333333", 0.8)
box(45.4, -0.2, 46.2, 1.0, 0, 2.6, "#5A5A5A", "#5A5A5A", "#333333", 0.8)
add_line((35.2, 0.4, 1.5), (45.4, 0.4, 1.5), "#3F3F3F", 1.4, 0.02)
add_poly([(34.2, 0.9, 2.6), (46.6, 0.9, 2.6), (46.0, 0.5, 2.25), (34.8, 0.5, 2.25)],
         "#8A6A3C", "none", 0.5, 1.0, 0.03)
box(30.6, 0.7, 34.2, 3.6, 0, 2.5, "#B8B4AB", "#E9E2D2", "#8F8F8F", 0.9, north=True)
win_y(31.5, 33.3, 0.7, 1.0, 1.8)

# ============================ VOIRIE ============================
paved([(34.2, 1.0), (46.6, 1.0), (50.2, 6.2), (30.6, 6.2)], color="#9B978F", ec="#7A7771")
paved([(30.6, 6.2), (50.2, 6.2), (50.2, 21.0), (30.6, 21.0)], color="#9B978F", ec="#7A7771")
paved([(72.6, 1.0), (79.4, 1.0), (79.4, 12.0), (70.2, 12.0)], color="#9B978F", ec="#7A7771")
paved([(94.6, 0), (98.6, 0), (98.6, 46.0), (94.6, 46.0)], color="#9B978F", ec="#7A7771")
paved([(96.0, 46.0), (98.0, 49.2), (94.0, 49.2)], color="#9B978F", ec="#7A7771")
# cour de retournement + manoeuvre garage
paved([(44.8, 22.0), (53.8, 22.0), (53.8, 30.0), (44.8, 30.0)], color="#C9C3B8", ec="#8F8980")
add_poly([(47.4, 24.6, 0.08), (51.2, 24.6, 0.08), (51.2, 27.6, 0.08), (47.4, 27.6, 0.08)],
         "#7FA95F", "#5E7F43", 0.5)
paved([(44.6, 8.8), (53.8, 8.8), (53.8, 22.0), (44.6, 22.0)], color="#C9C3B8", ec="#8F8980")
paved([(48.8, 30.0), (50.6, 30.0), (50.6, 52.0), (48.8, 52.0)], color="#C9C3B8", ec="#A29B8F")

# ============================ GARAGE ============================
box(28.6, 8.8, 44.6, 24.0, 0, 3.2, "#B8B4AB", "#9B978F", "#55524E", 1.0, east=True)
win_x(44.6, 10.2, 15.4, 0.2, 2.9, fc="#5F5C57", ec="#3E3C38")   # portes sectionnelles
win_x(44.6, 18.6, 23.8, 0.2, 2.9, fc="#5F5C57", ec="#3E3C38")
win_x(28.6, 14.4, 16.4, 0.6, 2.4)                                # vitrine showroom
add_line((29.6, 13.0, 3.2), (43.6, 13.0, 3.2), "#4A4A4A", 1.1, 0.02)
box(28.4, 8.6, 44.8, 24.2, 3.2, 3.55, "#8E8A83", "#8E8A83", "#5C5954", 0.8)
# liaison couverte garage -> villa (longe la facade ouest, hors emprise villa)
add_poly([(27.6, 24.0, 0), (28.6, 24.0, 0), (28.6, 52.2, 0), (27.6, 52.2, 0)],
         "#C9C3B8", "#A29B8F", 0.5)
for py in np.arange(25.5, 51.0, 3.0):
    add_line((27.9, py, 0), (27.9, py, 2.6), "#8A6A3C", 1.0, 0.01)
    add_line((28.3, py, 0), (28.3, py, 2.6), "#8A6A3C", 1.0, 0.01)
add_poly([(27.5, 24.0, 2.6), (28.7, 24.0, 2.6), (28.7, 52.2, 2.6), (27.5, 52.2, 2.6)],
         "#BFA97E", "#A79B82", 0.5, 1.0, 0.03)

# ============================ VILLA ============================
VX0, VY0, VX1, VY1 = 28.6, 47.0, 51.6, 64.0
GLASS = "#A9CCE8"; GLASS_E = "#7FA0C0"
SOLID = "#EFE8DA"; CONC = "#B8B4AB"

# socle / RDC
box(VX0, VY0, VX1, VY1, 0.15, 0.35, CONC, CONC, "#8F8F8F", 0.8)
box(VX0, VY0, VX1, VY1, 0.35, 3.4, SOLID, SOLID, "#55524E", 1.1, north=True, east=True)
win_y(30.3, 33.6, VY0, 0.9, 3.0)      # suite invites - sud
win_y(36.0, 41.8, VY0, 0.9, 3.0)      # salon principal - mur rideau
win_y(44.1, 50.1, VY0, 0.9, 3.0)      # salon familial - sud
win_x(VX1, 48.5, 50.5, 0.9, 2.8)      # salon familial - est
win_x(VX1, 52.8, 54.4, 0.3, 3.0)      # entree principale
win_x(VX1, 61.2, 63.2, 0.9, 2.8)      # salle a manger - est
win_x(VX0, 49.2, 50.2, 0.9, 2.6)      # suite SDB - ouest
win_x(VX0, 53.5, 54.5, 0.9, 2.0)
win_x(VX0, 55.4, 56.4, 0.9, 2.0)
win_x(VX0, 59.0, 60.0, 0.9, 2.0)
win_x(VX0, 61.8, 62.9, 0.9, 2.0)
win_y(35.4, 37.4, VY1, 0.9, 2.9)      # cuisine - nord
win_y(39.2, 40.8, VY1, 0.9, 2.9)      # salon de reception - nord

# R+1
box(VX0, VY0, 36.0, VY1, 3.4, 6.6, SOLID, SOLID, "#55524E", 1.0, north=True, east=True)
box(36.0, 55.6, 41.8, VY1, 3.4, 6.6, SOLID, SOLID, "#55524E", 1.0, north=True, east=True)
box(41.8, VY0, VX1, 51.6, 3.4, 6.6, SOLID, SOLID, "#55524E", 1.0, north=True, east=True)
box(41.8, 60.4, VX1, VY1, 3.4, 6.6, SOLID, SOLID, "#55524E", 1.0, north=True, east=True)
win_y(30.8, 32.8, VY0, 4.0, 5.4)      # CH4
win_y(34.5, 35.5, VY0, 4.0, 5.4)      # couloir
win_y(42.6, 44.6, VY0, 4.0, 5.4)      # mezzanine - fenetres
win_y(46.4, 48.4, VY0, 4.0, 5.4)
win_y(49.6, 51.0, VY0, 4.0, 5.4)
win_y(36.4, 38.0, VY0, 4.0, 5.2)      # SDB parentale - fenetre haute
win_y(39.4, 41.0, VY0, 4.0, 5.2)      # dressing - fenetre haute
win_x(VX0, 52.0, 53.8, 4.0, 5.4)      # bureau
win_x(VX0, 55.0, 56.8, 4.0, 5.4)
win_x(VX0, 61.8, 63.0, 4.0, 5.4)      # chambre parentale
win_x(VX1, 48.5, 50.5, 4.0, 5.4)      # mezzanine - est
win_x(VX1, 61.4, 63.0, 4.0, 5.4)      # CH3
win_x(VX1, 52.6, 54.6, 4.0, 5.4)      # fenetre haute sur hall
win_y(31.6, 37.6, VY1, 4.0, 5.4)      # chambre parentale - nord
win_y(43.0, 44.8, VY1, 4.0, 5.4)      # CH2 - nord
# balustrades vitrees interieures sur les vides
win_y(38.2, 41.8, 55.6, 3.4, 6.6)     # dressing - balustrade vitree
win_x(36.0, 47.0, 55.6, 3.4, 6.6)     # couloir - balustrade
# passerelle verriere
box(46.5, 51.6, 47.5, 60.2, 6.55, 6.75, "#EAF3F8", "#CFE3E8", "#7FA0C0", 0.7)
add_line((46.5, 51.6, 6.75), (46.5, 60.2, 6.75), "#7FA0C0", 0.6)
add_line((47.5, 51.6, 6.75), (47.5, 60.2, 6.75), "#7FA0C0", 0.6)

# R+2
box(VX0, VY0, VX1, VY1, 6.6, 9.8, SOLID, SOLID, "#55524E", 1.1, north=True, east=True)
win_y(36.6, 39.0, VY0, 7.3, 8.8)      # salon prive panoramique - 2 grandes fenetres
win_y(39.6, 41.2, VY0, 7.3, 8.8)
win_y(44.0, 45.6, VY0, 7.3, 8.8)      # salle de sport - 3 fenetres
win_y(46.2, 47.8, VY0, 7.3, 8.8)
win_y(48.4, 49.4, VY0, 7.3, 8.8)
win_y(30.8, 32.8, VY0, 7.3, 8.8)
win_y(34.5, 35.5, VY0, 7.3, 8.8)
win_x(VX1, 48.2, 50.2, 7.3, 8.8)      # sport - est
win_x(VX1, 52.6, 54.6, 7.3, 8.8)      # jeux - est
win_x(VX0, 48.0, 49.0, 7.3, 8.8)
win_x(VX0, 52.6, 53.8, 7.3, 8.8)
win_x(VX0, 56.6, 57.8, 7.3, 8.8)
win_x(VX0, 61.2, 62.4, 7.3, 8.8)
win_y(31.2, 33.2, VY1, 7.3, 8.8)      # CH5
win_y(35.0, 36.8, VY1, 7.3, 8.8)      # etude
win_y(38.8, 40.8, VY1, 7.3, 8.8)      # lounge
# balcon filant
box(36.0, 45.1, 41.8, 47.0, 9.55, 9.72, "#D8D0BE", "#D8D0BE", "#A79B82", 0.6)
add_poly([(36.0, 45.1, 9.72), (41.8, 45.1, 9.72), (41.8, 45.1, 10.9), (36.0, 45.1, 10.9)],
         "#BFD9EA", "#6E96B5", 0.6)

# toiture
box(VX0, VY0, VX1, VY1, 9.8, 10.15, "#E4DFD2", "#E4DFD2", "#55524E", 1.0)
box(VX0 + 0.15, VY0 + 0.15, VX1 - 0.15, VY1 - 0.15, 10.15, 10.95, "#C9C2B0", "#C9C2B0",
    "#8F8F8F", 0.8)
for rx in np.arange(31.4, 48.0, 1.75):
    add_poly([(rx, 50.2, 10.15), (rx + 1.35, 50.2, 10.15), (rx + 1.25, 52.0, 10.75),
              (rx - 0.1, 52.0, 10.75)], "#3E5F8A", "#2E4A6E", 0.5)
    add_poly([(rx, 52.8, 10.15), (rx + 1.35, 52.8, 10.15), (rx + 1.25, 54.6, 10.75),
              (rx - 0.1, 54.6, 10.75)], "#3E5F8A", "#2E4A6E", 0.5)
add_poly([(34.5, 56.0, 10.15), (37.5, 56.0, 10.15), (37.5, 59.6, 10.15), (34.5, 59.6, 10.15)],
         "#A9CCE8", "#7FA0C0", 0.5)
add_poly([(38.5, 56.0, 10.15), (41.5, 56.0, 10.15), (41.5, 59.6, 10.15), (38.5, 59.6, 10.15)],
         "#A9CCE8", "#7FA0C0", 0.5)
add_poly([(41.8, 60.4, 10.15), (51.6, 60.4, 10.15), (51.6, 64.0, 10.15), (41.8, 64.0, 10.15)],
         "#E8DFC8", "#A79B82", 0.6)
for sx in np.arange(42.6, 51.0, 1.0):
    add_line((sx, 60.8, 10.15), (sx, 63.6, 10.15), "#BFA97E", 0.7, 0.01)
add_line((42.2, 60.6, 10.15), (51.2, 60.6, 10.15), "#BFA97E", 0.7, 0.01)
add_line((42.2, 63.6, 10.15), (51.2, 63.6, 10.15), "#BFA97E", 0.7, 0.01)
# brise-soleil horizontal au-dessus du bandeau vitre RDC
add_poly([(36.0, 46.8, 3.62), (41.8, 46.8, 3.62), (41.8, 46.8, 3.76), (36.0, 46.8, 3.76)],
         "#7A5A34", "none")
add_poly([(43.6, 46.8, 3.62), (50.2, 46.8, 3.62), (50.2, 46.8, 3.76), (43.6, 46.8, 3.76)],
         "#7A5A34", "none")

# ============================ TERRASSE / PISCINE ============================
add_poly([(33.2, 43.4, 0.75), (46.8, 43.4, 0.75), (46.8, 47.0, 0.75), (33.2, 47.0, 0.75)],
         "#E8DFC8", "#A79B82", 0.6)
for sx in np.arange(33.8, 46.4, 1.05):
    add_line((sx, 43.4, 3.6), (sx, 47.0, 3.6), "#BFA97E", 0.6, 0.02)
add_line((33.2, 43.4, 3.6), (46.8, 43.4, 3.6), "#BFA97E", 0.8, 0.02)
add_line((33.2, 47.0, 3.6), (46.8, 47.0, 3.6), "#BFA97E", 0.8, 0.02)
for px in (33.4, 38.6, 44.0, 46.6):
    add_line((px, 44.6, 0.75), (px, 44.6, 3.6), "#8A6A3C", 1.2, 0.02)
add_poly([(33.2, 39.1, 0.35), (46.8, 39.1, 0.35), (46.8, 43.4, 0.35), (33.2, 43.4, 0.35)],
         "#7FC4E8", "#4C93BC", 0.9)
add_poly([(33.2, 39.1, 0.6), (46.8, 39.1, 0.6), (46.8, 43.4, 0.6), (33.2, 43.4, 0.6)],
         "#A8DCF2", "none", 0, 0.55)
add_line((33.2, 39.1, 0.35), (46.8, 39.1, 0.35), "#FFFFFF", 1.2, 0.02)
add_poly([(33.2, 39.0, 0.35), (46.8, 39.0, 0.35), (46.8, 39.0, 0.0), (33.2, 39.0, 0.0)],
         "#4C93BC", "#4C93BC", 0.6)
for tx in (34.0, 38.0, 42.0, 45.0):
    add_poly([(tx, 44.2, 0.8), (tx + 2.4, 44.2, 0.8), (tx + 2.2, 45.2, 0.95), (tx + 0.2, 45.2, 0.95)],
             "#F4EFE3", "#B0A68E", 0.5)
box(48.4, 44.8, 51.6, 47.0, 0.75, 1.3, "#A9DCF2", "#9BD6F2", "#5FA8CE", 0.9)
add_poly([(48.5, 44.9, 1.0), (51.5, 44.9, 1.0), (51.5, 46.9, 1.0), (48.5, 46.9, 1.0)],
         "#BFE3F4", "none", 0, 0.8)
box(48.4, 40.4, 51.6, 44.4, 0, 2.8, "#E8DFC8", "#D8CDB4", "#9A8F7C", 0.9, north=True)
win_y(49.0, 51.0, 40.4, 0.7, 2.3)
box(25.8, 43.8, 28.6, 47.0, 0, 1.1, "#B8B4AB", "#C9C2B0", "#8F8F8F", 0.8)

# ============================ JARDIN ============================
add_poly([(33.2, 36.9, 0.03), (46.8, 36.9, 0.03), (46.8, 39.1, 0.03), (33.2, 39.1, 0.03)],
         "#BBD6A6", "none")
add_poly([(33.2, 32.2, 0.03), (46.8, 32.2, 0.03), (46.8, 36.9, 0.03), (33.2, 36.9, 0.03)],
         "#CDE3BC", "none")
for sx in np.arange(33.6, 38.6, 0.8):
    add_line((sx, 32.6, 0), (sx, 36.6, 0), "#8A6A3C", 0.8, 0.02)
add_line((33.4, 32.6, 2.7), (38.8, 32.6, 2.7), "#BFA97E", 0.7, 0.03)
add_line((33.4, 36.6, 2.7), (38.8, 36.6, 2.7), "#BFA97E", 0.7, 0.03)
for sx in np.arange(33.8, 38.5, 0.8):
    add_line((sx, 32.6, 2.7), (sx, 36.6, 2.7), "#BFA97E", 0.5, 0.03)
add_poly([(22.0, 22.5, 0.04), (34.0, 22.5, 0.04), (34.0, 25.1, 0.04), (22.0, 25.1, 0.04)],
         "#9CC57F", "#7FA95F", 0.5)
add_poly([(54.5, 23.0, 0.04), (65.5, 23.0, 0.04), (65.5, 25.4, 0.04), (54.5, 25.4, 0.04)],
         "#9CC57F", "#7FA95F", 0.5)
for hx in np.arange(46.2, 71.5, 1.1):
    tree(hx, 43.8, r=0.5, h=1.6, dark=True)
for px, py in ((31.8, 42.6), (48.2, 42.6), (31.6, 37.0), (48.4, 37.0), (29.8, 45.6), (52.0, 45.6)):
    tree(px, py, r=1.7, palm=True)
for tx, ty, rr in ((22, 40.5, 2.6), (55, 40.5, 2.6), (68, 40.5, 2.6), (14.5, 49.5, 2.2),
                   (26.5, 49.5, 2.2), (60, 49.5, 2.2), (72, 49.5, 2.2), (44.0, 30.0, 2.0),
                   (33.0, 27.5, 1.8), (46.0, 28.0, 1.8), (45.0, 32.6, 2.0), (51.5, 33.5, 2.2),
                   (33.4, 30.5, 2.2), (48.6, 30.0, 2.0)):
    tree(tx, ty, r=rr)
for yy in np.arange(6.5, 93, 8):
    tree(2.5, yy, r=1.5, h=4.2)
    tree(127.5, yy, r=1.5, h=4.2)
for xx in np.arange(6.5, 123, 8):
    tree(xx, 97.5, r=1.5, h=4.2)

# ============================ SOLAIRE ============================
add_poly([(86.4, 11.4, 0.05), (97.0, 11.4, 0.05), (97.0, 17.0, 0.05), (86.4, 17.0, 0.05)],
         "#E9E3D2", "#A29B8F", 0.6)
for rx in np.arange(87.2, 95.9, 2.2):
    add_poly([(rx, 12.0, 0.3), (rx + 1.5, 12.0, 0.3), (rx + 1.4, 13.2, 1.1), (rx - 0.1, 13.2, 1.1)],
             "#3E5F8A", "#2E4A6E", 0.5)
    add_poly([(rx, 13.9, 0.3), (rx + 1.5, 13.9, 0.3), (rx + 1.4, 15.1, 1.1), (rx - 0.1, 15.1, 1.1)],
             "#3E5F8A", "#2E4A6E", 0.5)
box(81.0, 11.0, 85.4, 14.4, 0, 2.6, "#B8B4AB", "#D8CDB4", "#9A8F7C", 0.9)

# ============================ ZONE D'ELEVAGE ============================
add_poly([(92, 46, 0.03), (128, 46, 0.03), (128, 74, 0.03), (92, 74, 0.03)],
         "#EAE2CC", "#A8A08E", 0.7)
gable(96.0, 48.4, 109.5, 57.4, 0, 3.2, 4.6, "#D8CDB4", "#8F8672", 0.9)
win_y(98.0, 101.0, 48.4, 1.1, 1.6)
win_y(103.0, 106.0, 48.4, 1.1, 1.6)
win_x(96.0, 50.4, 52.4, 1.1, 1.6)
gable(96.0, 58.6, 101.4, 62.8, 0, 2.6, 4.0, "#D8CDB4", "#9A8F7C", 0.9)
gable(102.0, 58.6, 109.5, 62.8, 0, 2.6, 4.0, "#C9DEEF", "#7FA0C0", 0.9)
add_poly([(103.5, 58.7, 2.62), (106.5, 58.7, 2.62), (106.5, 62.7, 2.62), (103.5, 62.7, 2.62)],
         "#8CCBE8", "#5FA8CE", 0.5)
gable(110.6, 48.4, 115.8, 52.8, 0, 2.4, 3.6, "#D8CDB4", "#9A8F7C", 0.9)
gable(116.4, 48.4, 123.4, 52.8, 0, 2.4, 3.6, "#EFE6D2", "#A29B8F", 0.9)
win_y(118.0, 122.0, 48.4, 0.9, 1.9)
gable(110.6, 55.6, 116.8, 60.0, 0, 2.4, 3.6, "#D8CDB4", "#9A8F7C", 0.9)
box(117.4, 55.6, 123.4, 60.0, 0, 1.2, "#9B978F", "#9B978F", "#7A7771", 0.8)
add_poly([(117.4, 60.0, 0), (123.4, 60.0, 0), (123.4, 61.6, 0), (117.4, 61.6, 0)],
         "#B9B2A6", "#8F8980", 0.5)
box(118.2, 59.4, 122.4, 62.6, 0.1, 1.6, "#C0392B", "#B03A2E", "#7A7771", 0.7)
add_poly([(96.6, 63.6, 0.05), (105.2, 63.6, 0.05), (105.2, 66.8, 0.05), (96.6, 66.8, 0.05)],
         "#E9E3D2", "#A29B8F", 0.5)
for rx in np.arange(97.2, 104.2, 2.0):
    add_poly([(rx, 64.0, 0.3), (rx + 1.4, 64.0, 0.3), (rx + 1.3, 65.4, 1.0), (rx - 0.1, 65.4, 1.0)],
             "#3E5F8A", "#2E4A6E", 0.5)
add_poly([(92, 67.2, 0.04), (108.8, 67.2, 0.04), (108.8, 73.4, 0.04), (92, 73.4, 0.04)],
         "#C7DCAF", "#A3BE8B", 0.5)
for fx in np.arange(92.4, 108.6, 1.35):
    add_line((fx, 67.2, 0), (fx, 67.2, 1.5), "#5c5340", 0.8, 0.02)
    add_line((fx, 73.4, 0), (fx, 73.4, 1.5), "#5c5340", 0.8, 0.02)
for fy in np.arange(67.8, 73.2, 1.35):
    add_line((92, fy, 0), (92, fy, 1.5), "#5c5340", 0.8, 0.02)
    add_line((108.8, fy, 0), (108.8, fy, 1.5), "#5c5340", 0.8, 0.02)
for hx in np.arange(105.8, 109.8, 0.9):
    tree(hx, 65.0, r=0.45, h=1.5, dark=True)
box(95.9, 45.9, 97.7, 46.9, 0, 1.6, "#4A4A4A", "#4A4A4A", "#333333", 0.7)

# ============================ RENDU ============================
polys.sort(key=lambda p: p[0])

fig = plt.figure(figsize=(26, 22), dpi=130)
ax = fig.add_axes([0.02, 0.02, 0.97, 0.93])
ax.set_aspect("equal"); ax.axis("off")
ax.set_xlim(-104, 128); ax.set_ylim(-8, 140)

for key, obj in polys:
    if isinstance(obj, MplPoly):
        ax.add_patch(obj)
    else:
        ax.add_line(obj)

def lbl(x, y, z, t, fs=7.5, c="#333333", bold=True, ha="center", dy=0.0, dx=0.0, rot=0):
    px, py = P(x, y, z)
    ax.text(px + dx, py + dy, t, fontsize=fs, color=c, rotation=rot,
            fontweight=("bold" if bold else "normal"), ha=ha, zorder=60)

lbl(40.1, 47.0, 12.3, "VILLA HORIZON  R+2", fs=12, c="#1B1B1B")
lbl(40.1, 47.0, 11.0, "23 x 17 m - 3 niveaux + toit-terrasse", fs=7, c="#555555", bold=False)
lbl(36.6, 7.0, 5.2, "GARAGE PRIVE - 8 PLACES", fs=8)
lbl(36.6, 7.0, 4.0, "atelier - lavage - bornes EV - showroom", fs=6.2, c="#666666", bold=False)
lbl(40.0, 38.0, 2.2, "PISCINE A DEBORDEMENT", fs=7.4, c="#1c5d86")
lbl(50.0, 44.8, 2.6, "JACUZZI", fs=5.6, c="#2f6d92")
lbl(50.0, 40.4, 4.0, "POOL HOUSE + BAR", fs=5.4, c="#555555")
lbl(49.3, 30.8, 2.2, "COUR DE RETOURNEMENT + MANOEUVRE", fs=6.2, c="#666666")
lbl(76.0, -0.6, 3.0, "ACCES DE SERVICE", fs=5.8, c="#555555")
lbl(91.7, 10.2, 4.2, "CENTRALE SOLAIRE PV", fs=6.4, c="#2E4A6E")
lbl(91.7, 10.2, 3.2, "+ BATTERIES", fs=5.4, c="#2E4A6E", bold=False)
lbl(110.0, 44.8, 2.6, "ZONE D'ELEVAGE DE LAPINS", fs=8.5, c="#5c5340")
lbl(110.0, 44.8, 1.6, "production - stockage - veterinaire - admin - quai", fs=5.8, c="#7a7060", bold=False)
lbl(100.0, 67.2, 2.6, "ENCLOS EXTERIEUR", fs=5.4, c="#5c5340")
lbl(40.4, -0.6, 4.4, "PORTAIL MONUMENTAL + POSTE DE GARDE", fs=6.2, c="#333333")
lbl(40.4, 19.6, 0.8, "ALLEE D'ACCES", fs=5.8, c="#666666")
lbl(12, 50, 1.0, "GRANDE COUR AVANT PAYSAGEE", fs=6.4, c="#4a6b40")
lbl(28.2, 38.0, 3.4, "LIAISON COUVERTE", fs=5.0, c="#8a6d3f", rot=90)
lbl(36.4, 32.2, 1.4, "PERGOLA BBQ", fs=5.4, c="#8a6d3f")
lbl(96.6, 46.2, 2.2, "ACCES ROUTIER PROPRE", fs=5.2, c="#7a7060")

# fleche nord
ax.add_patch(FancyArrowPatch((118, 100), (118, 110), arrowstyle="-|>",
             mutation_scale=16, color="#222222", lw=2.0, zorder=70))
ax.text(118, 98.5, "N", fontsize=11, fontweight="bold", ha="center", zorder=70)
# echelle 10 m
p0, p1 = P(6, -2.5, 0), P(16, -2.5, 0)
ax.add_line(Line2D([p0[0], p1[0]], [p0[1], p1[1]], lw=3.0, color="#333333", zorder=70))
ax.text((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + 2.2, "10 m", fontsize=8, ha="center", zorder=70)

ax.text(2, 133.5, "VILLA HORIZON - MAQUETTE 3D ISOMETRIQUE DU DOMAINE (VUE AERIENNE SUD-OUEST)",
        fontsize=13.5, fontweight="bold", color="#1B1B1B", zorder=70)
ax.text(2, 127.5, "Terrain 13 000 m2 | Villa R+2 | Garage 8 places | Piscine a debordement | "
        "Domaine d'elevage isole - conception conceptuelle a valider par architecte et ingenieurs locaux",
        fontsize=8, color="#555555", zorder=70)

fig.savefig(os.path.join(_BASE, "06_maquette_3d_domaine.png"), facecolor="#FFFFFF",
            bbox_inches="tight", dpi=140)
print("OK maquette 3D")
