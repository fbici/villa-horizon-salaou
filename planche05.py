# -*- coding: utf-8 -*-
"""
VILLA HORIZON - Planche 05/06 - ELEVATION SUD + COUPE A-A + PLAN TOITURE
"""
# Chemin portable : les fichiers sont generes dans le dossier du script
import os
_BASE = os.path.dirname(os.path.abspath(__file__))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, Circle, Polygon, FancyArrowPatch
from matplotlib.lines import Line2D
from plan_utils import wall, rect, label, dim, north, title_block

plt.rcParams["font.family"] = "DejaVu Sans"

fig = plt.figure(figsize=(24, 19.5), dpi=130)

# ============================================================
# 1) ELEVATION SUD
# ============================================================
ax1 = fig.add_axes([0.045, 0.545, 0.91, 0.42])
ax1.set_aspect("equal"); ax1.axis("off")
ax1.set_xlim(-3.5, 27.5); ax1.set_ylim(-3.2, 14.2)

GLASS = "#A9CCE8"; GLASS_D = "#7FA0C0"; SOLID = "#E9E2D2"; SOLID_D = "#C9C2B0"
METAL = "#4A4A4A"; CONC = "#B8B4AB"

# sol
ax1.add_line(Line2D([-3.5, 27.5], [0, 0], lw=2.2, color="#8F8A80", zorder=4))
label(ax1, 24.9, -0.5, "TERRAIN NATUREL +0,00", fs=5.6, c="#666666", ha="right")

# piscine (a l'avant-plan)
ax1.add_patch(Polygon([(4.6, -1.5), (18.2, -1.5), (18.2, -0.15), (4.6, -0.15)],
             fc="#8CCBE8", ec="#4C93BC", lw=1.2, zorder=3))
ax1.add_line(Line2D([4.6, 18.2], [-0.15, -0.15], lw=1.6, color="#BFE3F4", zorder=4))
label(ax1, 11.4, -0.85, "PISCINE A DEBORDEMENT (bord sud affleurant)", fs=5.6, c="#2f6d92", bold=True)
ax1.add_patch(Rectangle((4.4, -0.15), 13.8, 0.6, fc="#EDE0C0", ec="#C3B18C", lw=0.7, zorder=3))
label(ax1, 11.4, 0.15, "PLAGE - TERRASSE BOIS", fs=5.0, c="#8a7344")

# socle / RDC
ax1.add_patch(Rectangle((0, 0.6), 23, 2.8, fc=SOLID, ec="#55524E", lw=1.8, zorder=2))
# R+1
ax1.add_patch(Rectangle((0, 3.4), 23, 3.2, fc="#EFE8DA", ec="#55524E", lw=1.6, zorder=2))
# R+2
ax1.add_patch(Rectangle((0, 6.6), 23, 3.2, fc="#EFE8DA", ec="#55524E", lw=1.6, zorder=2))
# acrotere
ax1.add_patch(Rectangle((0, 9.8), 23, 1.2, fc=CONC, ec="#55524E", lw=1.6, zorder=2))
ax1.add_line(Line2D([-0.15, 23.15], [11.0, 11.0], lw=2.4, color=METAL, zorder=5))

# vitrages RDC
ax1.add_patch(Rectangle((1.7, 0.6), 3.3, 2.8, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))
ax1.add_patch(Rectangle((7.4, 0.6), 5.8, 2.8, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))
ax1.add_patch(Rectangle((15.5, 0.6), 6.0, 2.8, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))
# meneaux
for gx in np.arange(7.4, 13.2, 1.2):
    ax1.add_line(Line2D([gx, gx], [0.6, 3.4], lw=1.0, color="#5E8FB0", zorder=4))
for gx in np.arange(15.5, 21.5, 1.5):
    ax1.add_line(Line2D([gx, gx], [0.6, 3.4], lw=1.0, color="#5E8FB0", zorder=4))

# R+1 : murs pleins (revêtement pierre/bois) + fenêtres régulières
ax1.add_patch(Rectangle((7.4, 3.4), 5.8, 3.2, fc=SOLID_D, ec="#55524E", lw=1.0, zorder=2))
ax1.add_patch(Rectangle((13.2, 3.4), 9.8, 3.2, fc=SOLID_D, ec="#55524E", lw=1.0, zorder=2))
for gx in np.arange(7.8, 13.0, 0.85):
    ax1.add_line(Line2D([gx, gx], [3.4, 6.6], lw=0.5, color="#B4A88E", zorder=2))
ax1.add_patch(Rectangle((2.2, 3.9), 2.0, 1.5, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))
ax1.add_patch(Rectangle((5.9, 3.9), 1.0, 1.5, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))
ax1.add_patch(Rectangle((8.0, 4.3), 1.4, 1.1, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))
ax1.add_patch(Rectangle((10.8, 4.3), 1.6, 1.1, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))
ax1.add_patch(Rectangle((14.2, 3.9), 1.8, 1.5, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))
ax1.add_patch(Rectangle((17.0, 3.9), 1.8, 1.5, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))
ax1.add_patch(Rectangle((19.8, 3.9), 1.8, 1.5, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))

# R+2 : murs pleins + grandes fenêtres
ax1.add_patch(Rectangle((7.4, 6.6), 5.8, 3.2, fc=SOLID_D, ec="#55524E", lw=1.0, zorder=2))
ax1.add_patch(Rectangle((15.0, 6.6), 6.0, 3.2, fc=SOLID_D, ec="#55524E", lw=1.0, zorder=2))
for gx in np.arange(7.8, 13.0, 0.85):
    ax1.add_line(Line2D([gx, gx], [6.6, 9.8], lw=0.5, color="#B4A88E", zorder=2))
ax1.add_patch(Rectangle((2.2, 7.1), 2.0, 1.4, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))
ax1.add_patch(Rectangle((5.9, 7.1), 1.0, 1.4, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))
ax1.add_patch(Rectangle((7.7, 7.1), 2.3, 1.9, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))
ax1.add_patch(Rectangle((10.7, 7.1), 2.0, 1.9, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))
ax1.add_patch(Rectangle((14.6, 7.1), 1.7, 1.4, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))
ax1.add_patch(Rectangle((16.9, 7.1), 1.7, 1.4, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))
ax1.add_patch(Rectangle((19.2, 7.1), 1.7, 1.4, fc=GLASS, ec=GLASS_D, lw=0.9, zorder=3))

# fenetre suite invites RDC ouest
ax1.add_patch(Rectangle((0.25, 1.3), 1.0, 1.6, fc=GLASS, ec=GLASS_D, lw=0.8, zorder=3))

# brise-soleil horizontal (protection solaire du bandeau vitre RDC)
ax1.add_patch(Rectangle((7.4, 3.62), 5.8, 0.14, fc="#7A5A34", ec="none", zorder=5))
ax1.add_patch(Rectangle((15.5, 3.62), 6.0, 0.14, fc="#7A5A34", ec="none", zorder=5))
# casquette R+2
ax1.add_patch(Rectangle((6.9, 10.0), 6.8, 0.28, fc="#7A5A34", ec="none", zorder=5))
# balcon filant R+2
ax1.add_patch(Rectangle((7.4, 9.6), 5.8, 0.14, fc="#B8B4AB", ec="none", zorder=5))
ax1.add_patch(Rectangle((7.2, 9.6), 0.16, 1.35, fc="#6E96B5", ec="none", zorder=5))
ax1.add_patch(Rectangle((13.0, 9.6), 0.16, 1.35, fc="#6E96B5", ec="none", zorder=5))
ax1.add_patch(Rectangle((7.2, 10.75), 5.96, 0.12, fc="#6E96B5", ec="none", zorder=5))
label(ax1, 10.3, 10.2, "BALCON FILANT - GARDE-CORPS VITRE", fs=4.8, c="#2f4d68")

# pergola RDC
for px in (4.6, 9.0, 13.4, 18.2):
    ax1.add_patch(Rectangle((px - 0.06, 0.6), 0.12, 3.2, fc="#8A6A3C", ec="none", zorder=5))
for sx in np.arange(4.9, 18.2, 0.75):
    ax1.add_line(Line2D([sx, sx + 0.5], [3.85, 3.75], lw=0.9, color="#8A6A3C", zorder=5))

# palmiers
for pxx, psc in ((1.2, 1.0), (21.8, 1.0)):
    ax1.add_line(Line2D([pxx, pxx], [0, 4.4 * psc], lw=1.6, color="#7A6A4A", zorder=6))
    for ang in np.arange(-60, 61, 30):
        x2 = pxx + 1.7 * psc * np.cos(np.radians(ang))
        y2 = 4.4 * psc + 1.0 * psc * np.sin(np.radians(ang))
        ax1.add_patch(FancyArrowPatch((pxx, 4.4 * psc), (x2, y2), arrowstyle="-",
                     mutation_scale=6, color="#4E7F43", lw=3.2, zorder=6))

# niveaux + cotes
for yv, tv in ((0.6, "RDC  +0,60"), (3.4, "R+1  +3,40"), (6.6, "R+2  +6,60"),
               (9.8, "ACROTERE  +9,80"), (11.0, "+11,00")):
    ax1.add_line(Line2D([-1.6, 0], [yv, yv], lw=0.8, color="#7A7A7A", zorder=5))
    label(ax1, -2.3, yv, tv, fs=6.2, c="#555555", ha="right")
ax1.add_line(Line2D([-1.6, -1.6], [0.6, 11.0], lw=0.9, color="#555555", zorder=5))

dim(ax1, 0, 12.4, 23, 12.4, "23,00 m", off=0.9, c="#4A4A4A", fs=6.8)
dim(ax1, 7.4, 13.6, 13.2, 13.6, "5,80 m (mur rideau)", off=0.7, c="#4A4A4A", fs=5.8)

label(ax1, 11.5, 12.9, "ELEVATION SUD - FAÇADE PISCINE", fs=11, c="#1B1B1B", bold=True)
label(ax1, 1.0, 12.9, "VILLA HORIZON", fs=8, c="#555555")
label(ax1, 10.3, 3.2, "SALON PRINCIPAL (BANDEAU VITRE RDC)", fs=5.6, c="#2f4d68", bold=True)
label(ax1, 18.5, 3.2, "SALON FAMILIAL", fs=5.6, c="#2f4d68", bold=True)
label(ax1, 18.5, 5.0, "MEZZANINE", fs=5.6, c="#2f4d68", bold=True)
label(ax1, 18.0, 8.2, "SALLE DE SPORT", fs=5.6, c="#2f4d68", bold=True)
label(ax1, 10.3, 5.0, "SDB + DRESSING (R+1)", fs=5.6, c="#2f4d68", bold=True)
label(ax1, 10.3, 8.2, "SALON PRIVE PANORAMIQUE", fs=5.6, c="#2f4d68", bold=True)
label(ax1, 10.3, 4.55, "REVETEMENT BOIS / PIERRE", fs=4.4, c="#8a6d3f")
label(ax1, 2.1, 5.0, "CH.4", fs=4.8, c="#2f4d68")
label(ax1, 2.1, 8.2, "RANG.", fs=4.8, c="#2f4d68")

# ============================================================
# 2) COUPE VERTICALE A-A (x = 11,0 m)
# ============================================================
ax2 = fig.add_axes([0.045, 0.045, 0.47, 0.46])
ax2.set_aspect("equal"); ax2.axis("off")
ax2.set_xlim(-9.5, 28.5); ax2.set_ylim(-3.4, 13.6)

# sol + piscine
ax2.add_line(Line2D([-9.5, 28.5], [0, 0], lw=2.0, color="#8F8A80", zorder=4))
ax2.add_patch(Polygon([(4.6, -1.4), (18.2, -1.4), (18.2, -0.1), (4.6, -0.1)],
             fc="#8CCBE8", ec="#4C93BC", lw=1.0, zorder=3))
ax2.add_patch(Rectangle((4.6, -0.1), 13.6, 0.85, fc="#EDE0C0", ec="#C3B18C", lw=0.7, zorder=3))
label(ax2, 11.4, -0.9, "BASSIN", fs=5.2, c="#2f6d92", bold=True)
label(ax2, 11.4, 0.32, "PLAGE +0,75", fs=5.0, c="#8a7344")

# dalle RDC + planchers
ax2.add_patch(Rectangle((0, 0.75), 23, 0.25, fc=CONC, ec="none", zorder=2))
ax2.add_patch(Rectangle((0, 3.4), 23, 0.3, fc=CONC, ec="none", zorder=2))
ax2.add_patch(Rectangle((0, 6.6), 23, 0.3, fc=CONC, ec="none", zorder=2))
ax2.add_patch(Rectangle((0, 9.8), 23, 0.35, fc=CONC, ec="none", zorder=2))

# murs facades (sud = x 0 ligne, nord = x 23)
# facade sud : bandeau vitre au RDC, murs pleins + fenetres aux etages
ax2.add_patch(Rectangle((0, 1.0), 0.28, 2.4, fc=GLASS, ec=GLASS_D, lw=0.7, zorder=3))
for gy in np.arange(1.4, 3.3, 0.55):
    ax2.add_line(Line2D([0, 0.28], [gy, gy], lw=0.7, color="#5E8FB0", zorder=4))
ax2.add_patch(Rectangle((0, 3.4), 0.28, 3.2, fc=SOLID, ec="#55524E", lw=1.0, zorder=3))
ax2.add_patch(Rectangle((0, 3.9), 0.28, 1.2, fc=GLASS, ec=GLASS_D, lw=0.7, zorder=4))
ax2.add_patch(Rectangle((0, 6.6), 0.28, 3.2, fc=SOLID, ec="#55524E", lw=1.0, zorder=3))
ax2.add_patch(Rectangle((0, 7.2), 0.28, 1.2, fc=GLASS, ec=GLASS_D, lw=0.7, zorder=4))
label(ax2, 2.4, 2.55, "BANDEAU VITRE RDC", fs=4.6, c="#2f4d68", bold=True)
label(ax2, 2.4, 4.8, "MUR PLEIN + FENETRE HAUTE", fs=4.2, c="#2f4d68")
# facade nord : mur 1,0-9,8 avec fenetres
ax2.add_patch(Rectangle((22.7, 1.0), 0.3, 9.15, fc=SOLID, ec="#55524E", lw=1.0, zorder=3))
ax2.add_patch(Rectangle((22.7, 1.6), 0.3, 1.6, fc=GLASS, ec=GLASS_D, lw=0.7, zorder=4))
ax2.add_patch(Rectangle((22.7, 7.1), 0.3, 1.8, fc=GLASS, ec=GLASS_D, lw=0.7, zorder=4))
# acrotere
ax2.add_patch(Rectangle((0, 10.15), 23, 0.85, fc=CONC, ec="#55524E", lw=1.2, zorder=3))
ax2.add_line(Line2D([-0.2, 23.2], [11.0, 11.0], lw=2.2, color=METAL, zorder=5))

# pergola au-dessus de la terrasse
ax2.add_patch(Rectangle((4.6, 3.55), 0.12, 0.5, fc="#8A6A3C", ec="none", zorder=5))
ax2.add_patch(Rectangle((18.2, 3.55), 0.12, 0.5, fc="#8A6A3C", ec="none", zorder=5))
for sx in np.arange(4.8, 18.3, 1.1):
    ax2.add_line(Line2D([sx, sx + 0.85], [4.05, 3.9], lw=1.0, color="#8A6A3C", zorder=5))

# volumes interieurs (coupe a x = 11 m)
# RDC : salon principal (double hauteur) 0 -> 13,2? plan-y 0-8,6 = salon ; 8,6-13,2 = galerie/vide
ax2.add_patch(Rectangle((0.3, 1.0), 8.3, 5.7, fc="#FDFAF3", ec="none", zorder=1))
label(ax2, 4.5, 4.6, "SALON PRINCIPAL\n(DOUBLE HAUTEUR)", fs=6.2, c="#555555", bold=True)
# luminaire suspendu
ax2.add_line(Line2D([4.5, 4.5], [6.9, 4.6], lw=0.7, color="#8A8A8A", zorder=4))
ax2.add_patch(Circle((4.5, 4.3), 0.35, fc="#E8D9A8", ec="#B9A868", lw=0.8, zorder=4))
# solive haute du vide
ax2.add_patch(Rectangle((8.3, 6.6), 0.25, 0.3, fc=CONC, ec="none", zorder=2))
ax2.add_patch(Rectangle((8.3, 6.6), 0.25, 3.5, fc="#CFE3E8", ec="#9BB8C0", lw=0.6, zorder=2))
label(ax2, 8.55, 8.35, "VERRIERE", fs=4.6, c="#4b718c", rot=90)
# dressing R+1 (plan-y 8,6 -> 13,2)
ax2.add_patch(Rectangle((8.55, 6.9), 4.65, 2.9, fc="#F4EFE3", ec="#8F8F8F", lw=0.9, zorder=2))
label(ax2, 10.9, 8.3, "DRESSING\n(R+1)", fs=5.4, c="#555555")
# garde-corps du dressing (est, sur le vide du hall)
ax2.add_line(Line2D([13.2, 13.2], [6.9, 9.8], lw=1.1, color="#5A5A5A", zorder=4))
ax2.add_patch(Rectangle((13.2, 9.0), 0.06, 0.8, fc="#6E96B5", ec="none", zorder=4))
# hall (vide double hauteur) 13,2 -> 23
ax2.add_patch(Rectangle((13.3, 1.0), 9.4, 5.7, fc="#EAF3F8", ec="none", zorder=1))
label(ax2, 18.0, 4.6, "HALL MONUMENTAL\n(VIDE R+1)", fs=6.0, c="#2f4d68", bold=True)
# luminaire du hall
ax2.add_line(Line2D([18.0, 18.0], [6.9, 5.0], lw=0.7, color="#8A8A8A", zorder=4))
ax2.add_patch(Circle((18.0, 4.7), 0.4, fc="#E8D9A8", ec="#B9A868", lw=0.8, zorder=4))
# R+2 : distribution + salon prive
ax2.add_patch(Rectangle((0.3, 6.9), 13.0, 2.9, fc="#FDFAF3", ec="#C9C2B0", lw=0.8, zorder=1))
ax2.add_patch(Rectangle((13.3, 6.9), 9.4, 2.9, fc="#FDFAF3", ec="#C9C2B0", lw=0.8, zorder=1))
label(ax2, 6.0, 8.3, "SALON PRIVE (R+2)", fs=5.6, c="#555555", bold=True)
label(ax2, 18.0, 8.3, "DISTRIBUTION (R+2)", fs=5.4, c="#555555")
# verriere zenithale
ax2.add_patch(Rectangle((13.4, 9.8), 9.2, 0.12, fc="#A9CCE8", ec="#7FA0C0", lw=0.5, zorder=3))
ax2.add_patch(Rectangle((5.6, 9.8), 7.0, 0.12, fc="#A9CCE8", ec="#7FA0C0", lw=0.5, zorder=3))
label(ax2, 18.0, 10.35, "VERRIERES ZENITHALES", fs=4.8, c="#2f4d68")
# panneaux solaires toiture
for kx in np.arange(3.0, 20.5, 2.2):
    ax2.add_patch(Polygon([(kx, 10.15), (kx + 1.7, 10.15), (kx + 1.55, 10.85), (kx - 0.15, 10.85)],
                 fc="#3E5F8A", ec="#2E4A6E", lw=0.6, zorder=4))
label(ax2, 11.0, 11.6, "CENTRALE PV TOITURE (vers centrale solaire + batteries)", fs=5.2, c="#2E4A6E", bold=True)

# annotations coupe
label(ax2, 2.0, 1.8, "RDC", fs=5.6, c="#8a8a8a", bold=True)
label(ax2, 17.0, 1.8, "RDC", fs=5.6, c="#8a8a8a", bold=True)
for yv, tv in ((0.75, "+0,75"), (3.4, "+3,40"), (6.6, "+6,60"), (9.8, "+9,80"), (11.0, "+11,00")):
    ax2.add_line(Line2D([25.2, 25.9], [yv, yv], lw=0.8, color="#7A7A7A", zorder=5))
    label(ax2, 26.5, yv, tv, fs=5.6, c="#555555", ha="left")
ax2.add_line(Line2D([25.2, 25.2], [0.75, 11.0], lw=0.9, color="#555555", zorder=5))
dim(ax2, 0, 12.6, 23, 12.6, "23,00 m", off=0.9, c="#4A4A4A", fs=6.6)
label(ax2, 11.5, 12.9, "COUPE VERTICALE A-A  (x = 11,0 m - axe salon/hall)", fs=10.5,
      c="#1B1B1B", bold=True)
# echelle humaine
ax2.add_patch(FancyArrowPatch((23.9, 1.0), (23.9, 2.8), arrowstyle="-|>",
             mutation_scale=10, color="#333333", lw=1.2, zorder=6))
label(ax2, 24.6, 1.9, "1,80 m", fs=5.4, c="#555555", ha="left")

# ============================================================
# 3) PLAN DE TOITURE
# ============================================================
ax3 = fig.add_axes([0.575, 0.045, 0.39, 0.46])
ax3.set_aspect("equal"); ax3.axis("off")
ax3.set_xlim(-2.6, 25.8); ax3.set_ylim(-2.6, 20.2)

rect(ax3, 0, 0, 23, 17, fc="#EFEADF", ec="#55524E", lw=2.0, z=1)
rect(ax3, 0.3, 0.3, 22.4, 16.4, fc="none", ec="#8F8F8F", lw=0.7, z=2)
label(ax3, 11.5, 16.6, "ACROTERE PERIPHERIQUE +0,60 m", fs=5.4, c="#666666")

# centrale photovoltaique
for ry, label_pv in ((3.2, None), (5.9, None)):
    for rx in np.arange(2.6, 19.9, 1.75):
        rect(ax3, rx, ry, 1.35, 2.2, fc="#3E5F8A", ec="#2E4A6E", lw=0.5, z=3)
label(ax3, 11.25, 8.1, "CENTRALE PV TOITURE - 40 PANNEAUX / 16 kWc", fs=6.2, c="#2E4A6E", bold=True)
label(ax3, 11.25, 7.3, "incline 8 deg sud - raccordee aux batteries (local technique)", fs=5.0, c="#2E4A6E")

# verrieres zenithales
rect(ax3, 5.9, 9.0, 3.0, 3.6, fc="#A9CCE8", ec="#7FA0C0", lw=1.0, z=3)
rect(ax3, 9.9, 9.0, 3.0, 3.6, fc="#A9CCE8", ec="#7FA0C0", lw=1.0, z=3)
for zx in (7.1, 8.3, 11.1, 12.3):
    ax3.add_line(Line2D([zx, zx], [9.0, 12.6], lw=0.6, color="#7FA0C0", zorder=4))
label(ax3, 9.4, 13.15, "VERRIERES ZENITHALES (distribution R+2)", fs=5.4, c="#2f4d68", bold=True)

# toiture-terrasse panoramique (sur cinema)
rect(ax3, 13.2, 13.4, 9.8, 3.6, fc="#E8DFC8", ec="#A79B82", lw=1.0, z=3)
label(ax3, 18.1, 16.35, "TOITURE-TERRASSE PANORAMIQUE", fs=6.0, c="#8a6d3f", bold=True)
label(ax3, 18.1, 15.6, "deck bois - pergola - salon exterieur", fs=5.0, c="#8a6d3f")
for sx in np.arange(13.8, 22.4, 1.0):
    ax3.add_line(Line2D([sx, sx], [14.0, 16.6], lw=0.6, color="#BFA97E", zorder=4))
ax3.add_patch(Circle((14.3, 14.5), 0.28, fc="#D9CBB2", ec="#A6957A", lw=0.6, zorder=4))
ax3.add_patch(Circle((15.3, 14.5), 0.28, fc="#D9CBB2", ec="#A6957A", lw=0.6, zorder=4))
ax3.add_patch(Rectangle((14.0, 15.3), 1.6, 0.7, fc="#FFFFFF", ec="#A6957A", lw=0.6, zorder=4))
ax3.add_patch(Rectangle((20.8, 14.0), 1.8, 0.7, fc="#FFFFFF", ec="#A6957A", lw=0.6, zorder=4))
# garde-corps
ax3.add_line(Line2D([13.2, 23], [13.4, 13.4], lw=1.1, color="#5A5A5A", zorder=4))
ax3.add_line(Line2D([23, 23], [13.4, 17], lw=1.1, color="#5A5A5A", zorder=4))
# acces escalier (depuis lounge R+2)
rect(ax3, 12.1, 13.6, 1.0, 2.6, fc="#F4EFE3", ec="#8F8F8F", lw=0.8, z=4)
for i in range(6):
    ax3.add_line(Line2D([12.1, 13.1], [14.0 + 0.4 * i, 14.0 + 0.4 * i], lw=0.6,
                        color="#6A6A6A", zorder=5))
label(ax3, 11.6, 14.9, "ESCALIER\nACCES", fs=4.4, c="#555555", rot=90)

# local technique toiture + drains
rect(ax3, 0.7, 0.7, 2.2, 2.0, fc="#D8CDB4", ec="#9A8F7C", lw=0.9, z=3)
label(ax3, 1.8, 1.7, "LOCAL TECH.\nCVC / PV", fs=4.8, c="#555555")
for dx, dy in ((0.9, 16.2), (22.1, 0.9)):
    ax3.add_patch(Circle((dx, dy), 0.35, fc="none", ec="#4C93BC", lw=0.9, zorder=4))
    label(ax3, dx, dy - 0.95, "NAISSANCE EP", fs=3.8, c="#4b718c")

# echelle humaine + fleche pente
label(ax3, 2.5, 18.4, "PENTE 1,5 % VERS NAISSANCES", fs=5.0, c="#666666")
ax3.add_patch(FancyArrowPatch((4.6, 17.9), (9.6, 17.9), arrowstyle="-|>",
             mutation_scale=10, color="#666666", lw=0.9, zorder=6))

dim(ax3, 0, 18.9, 23, 18.9, "23,00 m", off=0.6, c="#4A4A4A", fs=6.2)
dim(ax3, 24.6, 0, 24.6, 17, "17,00 m", off=0.6, c="#4A4A4A", fs=6.2)
north(ax3, 22.4, 18.3, s=0.75)
label(ax3, 11.5, 19.35, "PLAN DE TOITURE - R+2", fs=10.5, c="#1B1B1B", bold=True)

plt.savefig(os.path.join(_BASE, "05_elevation_coupe_toiture.png"), facecolor="#FFFFFF",
            bbox_inches="tight")
print("OK elevation + coupe + toiture")
