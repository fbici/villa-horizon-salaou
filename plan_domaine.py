# -*- coding: utf-8 -*-
"""
VILLA HORIZON - DOMAINE PRIVE CONTEMPORAIN (Abomey-Calavi, Bénin)
Plan 01/06 - PLAN MASSE DU DOMAINE
Terrain: 130 m x 100 m = 13 000 m2
Echelle: 1/500
"""
# Chemin portable : les fichiers sont generes dans le dossier du script
import os
_BASE = os.path.dirname(os.path.abspath(__file__))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch
import numpy as np

plt.rcParams["font.family"] = "DejaVu Sans"

# ---------- palette ----------
C_GRASS   = "#CDE3BC"; C_GRASS2 = "#BBD6A6"
C_GRAVEL  = "#E4DCC8"; C_ROAD   = "#8F8C86"
C_ASPH    = "#9B978F"; C_PAVER  = "#B9B2A6"; C_PAVER2 = "#C9C3B8"
C_WATER   = "#7FC4E8"; C_SPA    = "#9BD6F2"
C_TREE    = "#6FA25F"; C_TREE_D = "#4E7F43"; C_PALM = "#5E9B6F"
C_ROOF    = "#76736C"; C_ROOF2  = "#6B6862"
C_DECK    = "#CBB48E"; C_SAND   = "#E8D9B4"
C_SOLAR   = "#3E5F8A"; C_LIVESTOCK = "#D8CDB4"

def dim(x1, y1, x2, y2, off_x, off_y, t, fs=6.4, c="#7A7A7A", rot=0):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="<->", color=c, lw=0.8, shrinkA=0, shrinkB=0))
    ax.text((x1+x2)/2+off_x, (y1+y2)/2+off_y, t, ha="center", va="center",
            fontsize=fs, color=c, rotation=rot, zorder=9)

def label(x, y, t, fs=6.6, c="#333333", rotation=0, weight="normal", style="normal", zorder=8):
    ax.text(x, y, t, ha="center", va="center", fontsize=6.6 if fs is None else fs, color=c,
            rotation=rotation, weight=weight, zorder=zorder, style=style)

# ---------- figure ----------
fig, ax = plt.subplots(figsize=(22, 16.2), dpi=130)
ax.set_xlim(-6, 136); ax.set_ylim(-6, 106)
ax.set_aspect("equal"); ax.axis("off")

# ================= FOND DE TERRAIN =================
ax.add_patch(mpatches.Rectangle((0, 0), 130, 100, fc="#E7EFDA", ec="none"))
gx = np.linspace(0, 130, 27); gy = np.linspace(0, 100, 21)
for i, x0 in enumerate(gx[:-1]):
    for j, y0 in enumerate(gy[:-1]):
        if (i+j) % 2 == 0:
            ax.add_patch(mpatches.Rectangle((x0, y0), 5, 5, fc=C_GRASS, ec="none"))

# arbres d'alignement le long de la clôture (symbole simple, positionnés sur les retraits)
for yy in np.arange(6.5, 93, 8):
    ax.add_patch(mpatches.Circle((2.5, yy), 1.25, fc=C_TREE, ec=C_TREE_D, lw=0.7, zorder=2))
    ax.add_patch(mpatches.Circle((127.5, yy), 1.25, fc=C_TREE, ec=C_TREE_D, lw=0.7, zorder=2))
for xx in np.arange(6.5, 123, 8):
    ax.add_patch(mpatches.Circle((xx, 97.5), 1.25, fc=C_TREE, ec=C_TREE_D, lw=0.7, zorder=2))

# ================= CLOTURE DU DOMAINE =================
ax.plot([0, 130], [0, 0], color="#3F3F3F", lw=3.4, solid_capstyle="round", zorder=9)
ax.plot([0, 130], [100, 100], color="#3F3F3F", lw=3.4, zorder=9)
ax.plot([0, 0], [0, 100], color="#3F3F3F", lw=3.4, zorder=9)
ax.plot([130, 130], [0, 100], color="#3F3F3F", lw=3.4, zorder=9)
# trait intérieur (poteaux)
ax.plot([0.45, 0.45], [0, 100], color="#6B6B6B", lw=1.2, zorder=9)
ax.plot([129.55, 129.55], [0, 100], color="#6B6B6B", lw=1.2, zorder=9)
ax.plot([0, 130], [0.45, 0.45], color="#6B6B6B", lw=1.2, zorder=9)
ax.plot([0, 130], [99.55, 99.55], color="#6B6B6B", lw=1.2, zorder=9)

# ================= VOIE PUBLIQUE =================
ax.add_patch(mpatches.Rectangle((-6, -6), 142, 6, fc="#D8D4CA", ec="none", zorder=1))
ax.add_patch(mpatches.Rectangle((-6, -2.2), 142, 2.2, fc="#B9B5AB", ec="none", zorder=1))
ax.plot([-6, 136], [-1.05, -1.05], color="#FFFFFF", lw=0.9, ls=(0, (6, 4)), zorder=2)
label(44, -4.0, "VOIE PUBLIQUE - ACCES PRINCIPAL", fs=7.5, c="#555555", weight="bold")

# ================= ENTREE PRINCIPALE =================
# portail monumental + retrait
ax.add_patch(mpatches.Rectangle((35.2, 0.25), 10.2, 0.75, fc="#4A4A4A", ec="#2F2F2F", lw=1, zorder=10))
label(40.3, 1.55, "PORTAIL COULISSANT AUTOMATIQUE", fs=5.9, c="#333333", weight="bold")
# piliers
for px in (34.6, 46.0):
    ax.add_patch(mpatches.Rectangle((px, 0.15), 0.9, 0.9, fc="#5A5A5A", ec="#333333", lw=0.8, zorder=10))
# poste de contrôle / garde
ax.add_patch(mpatches.Rectangle((30.6, 0.7), 3.6, 2.9, fc="#E8E2D4", ec="#8A8A8A", lw=1.2, zorder=10))
label(32.4, 2.15, "POSTE DE\nGARDE", fs=5.8, c="#444444", weight="bold")
ax.add_patch(mpatches.Circle((34.1, 3.05), 0.28, fc="#333333", ec="none", zorder=10))
# auvent d'entrée
ax.add_patch(mpatches.Rectangle((24.2, 3.6), 20.6, 2.4, fc="none", ec="#B07A3B", lw=1.6, zorder=10))
label(34.5, 4.8, "AUVENT METALLIQUE + ECLAIRAGE LED", fs=5.6, c="#8a5a1f")
# route intérieure principale
ax.add_patch(mpatches.Polygon([(34.2, 1.0), (46.6, 1.0), (50.2, 6.2), (30.6, 6.2)],
             fc=C_ASPH, ec="#7A7771", lw=0.8, zorder=3))
ax.add_patch(mpatches.Polygon([(30.6, 6.2), (50.2, 6.2), (50.2, 21.0), (30.6, 21.0)],
             fc=C_ASPH, ec="#7A7771", lw=0.8, zorder=3))
# bordure dallée
ax.add_patch(mpatches.Rectangle((29.8, 6.2), 21.2, 1.0, fc=C_PAVER2, ec="#A29B8F", lw=0.6, zorder=2))
# haie
for hx in np.arange(29.0, 50.5, 1.3):
    ax.add_patch(mpatches.Circle((hx, 6.35), 0.5, fc="#7FA95F", ec="none", zorder=2))

# cour avant paysagée
for cx in (22, 55, 68):
    ax.add_patch(mpatches.Circle((cx, 40.5), 1.7, fc=C_TREE, ec=C_TREE_D, lw=0.7, zorder=2))
for cx2 in (14.5, 26.5, 60, 72):
    ax.add_patch(mpatches.Circle((cx2, 49.5), 1.4, fc=C_TREE, ec=C_TREE_D, lw=0.7, zorder=2))
ax.add_patch(mpatches.Rectangle((22, 22.5), 12, 2.6, fc=C_GRASS2, ec="#A3BE8B", lw=0.6, zorder=2))
label(28, 23.8, "MASSIFS\nDECORATIFS", fs=5.4, c="#5c7a4a")
ax.add_patch(mpatches.Rectangle((54.5, 23.0), 11, 2.4, fc=C_GRASS2, ec="#A3BE8B", lw=0.6, zorder=2))
label(60, 24.2, "MASSIFS\nDECORATIFS", fs=5.4, c="#5c7a4a")

# espace de retournement / cour d'honneur (rectangle + raquette)
ax.add_patch(mpatches.Rectangle((44.8, 22.0), 9.0, 8.0, fc=C_PAVER, ec="#8F8980", lw=1.2, zorder=4))
ax.add_patch(mpatches.Rectangle((47.4, 24.6), 3.8, 3.0, fc="#7FA95F", ec="#5E7F43", lw=0.8, zorder=5))
ax.add_patch(mpatches.Rectangle((44.6, 8.8), 9.2, 13.2, fc=C_PAVER, ec="#8F8980", lw=1.0, zorder=3))
label(49.3, 26.0, "COUR DE RETOURNEMENT\nET MANOEUVRE GARAGE", fs=6.0, c="#5b5b5b", weight="bold")

# ================= VILLA (empreinte 23 x 17, orientée Sud/Ouest) =================
VX, VY = 28.6, 47.0
def villa_rect(x, y, w, h, fc, ec="#55524E", lw=1.3, z=6):
    ax.add_patch(mpatches.Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw, zorder=z))
villa_rect(VX, VY, 22.8, 16.8, C_ROOF)
villa_rect(VX+2.2, VY+2.4, 18.4, 12.0, C_ROOF2)
villa_rect(VX+4.4, VY+4.8, 14.0, 7.2, C_ROOF)
# double hauteur verrière (skylight)
ax.add_patch(mpatches.Rectangle((VX+8.0, VY+6.2), 6.4, 3.4, fc="#A9CCE8", ec="#7FA0C0", lw=1.2, zorder=6))
label(VX+11.2, VY+7.9, "VERRIERE\nZENITHALE", fs=5.6, c="#2f4d68", weight="bold")
# terrasse / pergola arrière
ax.add_patch(mpatches.Rectangle((VX+1.6, VY-3.4), 19.6, 3.4, fc="#D9CDB2", ec="#A79B82", lw=1.0, zorder=5))
for sx in np.arange(VX+2.2, VX+20.6, 1.05):
    ax.plot([sx, sx], [VY-3.4, VY], color="#BFA97E", lw=0.55, zorder=5)
label(VX+11.4, VY-1.7, "TERRASSE / PERGOLA BOIS-METAL", fs=6.0, c="#8a6d3f", weight="bold")
label(VX+11.4, VY+14.8, "VILLA HORIZON  R+2", fs=9.5, c="#222222", weight="bold")
label(VX+11.4, VY+13.4, "23,0 m x 17,0 m - 3 niveaux", fs=6.6, c="#555555")
# espace cuisine extérieure
ax.add_patch(mpatches.Rectangle((VX+0.4, VY-3.6), 4.6, 4.0, fc="#EFE6D2", ec="#A29B8F", lw=1.0, zorder=5))
label(VX+2.7, VY-1.6, "CUISINE\nEXT.", fs=5.6, c="#6b5b3e")
# jacuzzi
ax.add_patch(mpatches.Rectangle((VX+20.4, VY-2.2), 3.2, 3.2, fc=C_SPA, ec="#5FA8CE", lw=1.4, zorder=5))
label(VX+22.0, VY-0.6, "JACUZZI", fs=5.8, c="#2f6d92", weight="bold")
# pool house
ax.add_patch(mpatches.Rectangle((VX+20.2, VY-5.0), 3.6, 2.6, fc="#D8CDB4", ec="#9A8F7C", lw=1.0, zorder=5))
label(VX+22.0, VY-3.7, "POOL\nHOUSE", fs=5.2, c="#5b5b5b")

# ================= GARAGE (16 x 15,2 - 8 places + atelier + lavage) =================
GX, GY = 28.6, 8.8
villa_rect(GX, GY, 16.0, 15.2, "#8E8A83", ec="#5C5954", lw=1.3)
# portes sectionnelles (face est, cote cour de manoeuvre)
for i in range(2):
    ax.add_patch(mpatches.Rectangle((GX+15.0, GY+1.4+i*8.4), 1.0, 5.2, fc="#5F5C57", ec="#3E3C38", lw=1.0, zorder=6))
# lanterneaux
ax.plot([GX+2.5, GX+13.5], [GY+13.9, GY+13.9], color="#4a4a4a", lw=1.4, zorder=6)
label(GX+7.6, GY+9.6, "GARAGE PRIVE", fs=7.6, c="#FFFFFF", weight="bold")
label(GX+7.6, GY+8.6, "8 PLACES - ATELIER - LAVAGE", fs=5.6, c="#EFEFEF")
label(GX+7.6, GY+4.2, "BORNES EV - SHOWROOM (facade ouest)", fs=5.2, c="#EFEFEF")
label(50.4, GY+7.6, "MANOEUVRE", fs=5.8, c="#666666")
# liaison couverte vers la villa (le long de la limite ouest du jardin)
ax.add_patch(mpatches.Rectangle((28.2, 24.0), 1.0, 22.6, fc=C_PAVER2, ec="#A29B8F", lw=0.6, zorder=5))
label(27.4, 35.3, "LIAISON COUVERTE VILLA <-> GARAGE", fs=5.4, c="#6a6a6a", rotation=90)
# chemin pieton cour -> entree principale
for py in np.arange(27.5, 50.5, 2.1):
    ax.add_patch(mpatches.Rectangle((48.8, py), 1.8, 1.0, fc=C_PAVER2, ec="#A29B8F", lw=0.5, zorder=4))
label(51.6, 39.0, "CHEMIN PIETON\nECLAIRE", fs=5.4, c="#6a6a6a", rotation=90)

# ================= ACCES DE SERVICE =================
ax.add_patch(mpatches.Polygon([(72.6, 1.0), (79.4, 1.0), (79.4, 12.0), (70.2, 12.0)],
             fc=C_ASPH, ec="#7A7771", lw=0.8, zorder=3))
ax.add_patch(mpatches.Rectangle((75.0, 0.35), 3.6, 0.7, fc="#4A4A4A", ec="#2F2F2F", lw=1, zorder=10))
label(76.8, 1.45, "PORTAIL DE SERVICE", fs=5.9, c="#333333", weight="bold")
# local technique extérieur
ax.add_patch(mpatches.Rectangle((81.0, 11.0), 4.4, 3.4, fc="#D8CDB4", ec="#9A8F7C", lw=1.0, zorder=5))
label(83.2, 12.7, "LOCAL TECH.\nENERGIE/EAU", fs=5.4, c="#555555")
# champ solaire
ax.add_patch(mpatches.Rectangle((86.4, 11.4), 10.6, 5.6, fc="#E9E3D2", ec="#A29B8F", lw=1.0, zorder=5))
for i, xx in enumerate(np.arange(87.2, 95.9, 1.75)):
    for yy in np.arange(12.0, 16.3, 1.4):
        ax.add_patch(mpatches.Rectangle((xx, yy), 1.35, 0.85, fc=C_SOLAR, ec="#2E4A6E", lw=0.5, zorder=6))
label(91.7, 18.3, "CENTRALE SOLAIRE PV", fs=6.4, c="#2E4A6E", weight="bold")
label(91.7, 17.4, "+ BATTERIES DE STOCKAGE", fs=5.4, c="#2E4A6E")

# ================= PISCINE =================
P1 = np.array([(VX+4.6, VY-8.6), (VX+18.2, VY-8.6), (VX+18.2, VY-12.9), (VX+4.6, VY-12.9)])
ax.add_patch(mpatches.Polygon(P1, fc=C_WATER, ec="#4C93BC", lw=1.6, zorder=5))
ax.add_patch(mpatches.Polygon(P1 + np.array([0, -0.0]), closed=True, fc="none", ec="#A8DCF2", lw=0.8, zorder=5))
label(VX+11.4, VY-10.75, "PISCINE A DEBORDEMENT", fs=7.4, c="#FFFFFF", weight="bold", zorder=9)
label(VX+11.4, VY-11.75, "18,0 m x 4,3 m", fs=5.6, c="#EAF6FC", zorder=9)
# escalier immergé
for st in range(4):
    ax.plot([VX+5.2, VX+7.0], [VY-8.9-st*0.45, VY-8.9-st*0.45], color="#FFFFFF", lw=0.8, zorder=6)
# plage
ax.add_patch(mpatches.Rectangle((VX+2.4, VY-7.4), 18.0, 4.0, fc=C_SAND, ec="#C3B18C", lw=1.0, zorder=5))
# transats
for ty in (VY-6.9, VY-5.3):
    for tx in (VX+3.6, VX+7.6, VX+11.6, VX+15.6):
        ax.add_patch(mpatches.Rectangle((tx, ty), 2.6, 1.0, fc="#F4EFE3", ec="#B0A68E", lw=0.6, zorder=6))
label(VX+11.4, VY-6.6, "PLAGE - TRANSATS", fs=5.8, c="#8a7344", zorder=8)
# douche extérieure
ax.add_patch(mpatches.Circle((VX+21.6, VY-7.4), 0.5, fc="#D8E9F5", ec="#5FA8CE", lw=1.0, zorder=6))
label(VX+23.4, VY-7.4, "DOUCHE EXT.", fs=5.2, c="#4b718c")
# muret bassin débordement
ax.add_patch(mpatches.Rectangle((VX+4.6, VY-13.2), 13.6, 0.5, fc="#C9C3B8", ec="#8F8980", lw=0.8, zorder=6))
# grand gazon arrière
ax.add_patch(mpatches.Rectangle((VX+2.0, VY-14.6), 20.0, 10.0, fc=C_GRASS2, ec="#A3BE8B", lw=0.8, zorder=2))
label(VX+12.0, VY-16.4, "GRAND GAZON", fs=7.0, c="#5c7a4a", weight="bold")
# palmiers
for pxy in ((VX+3.2, VY-4.4), (VX+19.8, VY-4.4), (VX+2.8, VY-15.6), (VX+21.2, VY-15.8),
            (VX+0.8, VY-7.0), (VX+23.2, VY-7.0)):
    ax.add_patch(mpatches.Circle((pxy[0], pxy[1]), 0.85, fc=C_PALM, ec="#3E6F4E", lw=0.8, zorder=7))
    ax.add_patch(mpatches.Circle((pxy[0], pxy[1]), 0.28, fc="#2F5A3C", ec="none", zorder=7))
# chemin paysager arrière
for py2 in np.arange(VX+4.0, VX+20.0, 2.4):
    ax.add_patch(mpatches.Rectangle((py2, VY-15.4), 1.5, 1.1, fc=C_PAVER2, ec="#A29B8F", lw=0.5, zorder=5))
label(VX+12.0, VY-17.6, "CHEMIN PAYSAGER + ECLAIRAGE BAS", fs=5.4, c="#6a6a6a")
# pergola jardin
ax.add_patch(mpatches.Rectangle((VX+3.6, VY-19.4), 5.6, 4.4, fc="#E2D8BE", ec="#A79B82", lw=1.0, zorder=5))
for sx in np.arange(VX+4.0, VX+8.8, 0.75):
    ax.plot([sx, sx], [VY-19.4, VY-15.0], color="#BFA97E", lw=0.5, zorder=5)
label(VX+6.4, VY-17.2, "PERGOLA\nBARBECUE", fs=5.6, c="#8a6d3f", weight="bold")
# arbres ombrage grand jardin
for tx3 in (VX+16.5, VX+24.5, VX+8.5):
    ax.add_patch(mpatches.Circle((tx3, VY-21.5), 1.6, fc=C_TREE, ec=C_TREE_D, lw=0.7, zorder=6))
# bancs
ax.add_patch(mpatches.Rectangle((VX+12.5, VY-18.4), 2.4, 0.6, fc="#C9B48E", ec="#8F7C52", lw=0.7, zorder=6))
label(VX+13.7, VY-17.55, "BANC", fs=4.8, c="#6b5b3e")

# haie séparative garage / jardin
for hx2 in np.arange(46.2, 71.5, 1.15):
    ax.add_patch(mpatches.Circle((hx2, 43.6), 0.48, fc="#7FA95F", ec="none", zorder=5))
label(58.5, 44.6, "HAIE PAYSAGERE", fs=5.4, c="#5c7a4a")

# ================= ZONE D'ELEVAGE =================
LX, LY = 92, 46
ax.add_patch(mpatches.Rectangle((LX, LY), 36, 28, fc="#EAE2CC", ec="#A8A08E", lw=1.4, zorder=5))
label(110, 72.6, "ZONE D'ELEVAGE DE LAPINS", fs=8.0, c="#5c5340", weight="bold", zorder=9)
label(110, 71.4, "ZONE TECHNIQUE ISOLEE - ACCES ROUTIER PROPRE", fs=5.8, c="#7a7060", zorder=9)
label(96, 45.4, "PORTAIL", fs=5.0, c="#555555")
ax.add_patch(mpatches.Rectangle((96.4, 47.6), 1.4, 0.7, fc="#4A4A4A", ec="#2F2F2F", lw=0.8, zorder=9))
# bâtiment production
ax.add_patch(mpatches.Rectangle((LX+4, LY+2.4), 13.5, 9.0, fc=C_LIVESTOCK, ec="#8F8672", lw=1.1, zorder=6))
ax.add_patch(mpatches.Rectangle((LX+4, LY+2.4), 13.5, 9.0, fc="none", ec="#5F9BBE", lw=0.7, ls=(0,(5,3)), zorder=6))
label(LX+10.75, LY+8.6, "BATIMENT D'ELEVAGE", fs=6.2, c="#4a4434", weight="bold")
label(LX+10.75, LY+7.5, "REPRODUCTION - MATERNITE", fs=5.4, c="#6a6250")
label(LX+10.75, LY+6.5, "JEUNES - ENGRAISSEMENT", fs=5.4, c="#6a6250")
# stockage aliment + réserve d'eau
ax.add_patch(mpatches.Rectangle((LX+4, LY+12.6), 5.4, 4.2, fc="#D8CDB4", ec="#9A8F7C", lw=1.0, zorder=6))
label(LX+6.7, LY+14.7, "STOCKAGE\nALIMENTS", fs=5.4, c="#555555")
ax.add_patch(mpatches.Rectangle((LX+10.0, LY+12.6), 7.5, 4.2, fc="#C9DEEF", ec="#7FA0C0", lw=1.0, zorder=6))
label(LX+13.75, LY+14.7, "RESERVE D'EAU +\nLOCAL TECHNIQUE", fs=5.2, c="#2f4d68")
# vétérinaire + admin
ax.add_patch(mpatches.Rectangle((LX+18.6, LY+2.4), 5.2, 4.4, fc="#D8CDB4", ec="#9A8F7C", lw=1.0, zorder=6))
label(LX+21.2, LY+4.6, "ESPACE\nVETERINAIRE", fs=5.4, c="#555555")
ax.add_patch(mpatches.Rectangle((LX+24.4, LY+2.4), 7.0, 4.4, fc="#EFE6D2", ec="#A29B8F", lw=1.0, zorder=6))
label(LX+27.9, LY+4.6, "BUREAU ADMIN.\n+ GESTION", fs=5.4, c="#555555")
# nettoyage / matériel
ax.add_patch(mpatches.Rectangle((LX+18.6, LY+7.6), 6.2, 4.4, fc="#D8CDB4", ec="#9A8F7C", lw=1.0, zorder=6))
label(LX+21.7, LY+9.8, "NETTOYAGE +\nMATERIEL", fs=5.4, c="#555555")
# aire de chargement
ax.add_patch(mpatches.Rectangle((LX+25.4, LY+7.6), 6.0, 4.4, fc=C_ASPH, ec="#7A7771", lw=1.0, zorder=6))
label(LX+28.4, LY+9.8, "QUAI DE\nCHARGEMENT", fs=5.4, c="#FFFFFF")
# quai couvert
ax.add_patch(mpatches.Rectangle((LX+25.4, LY+12.4), 6.0, 2.0, fc="#B9B2A6", ec="#8F8980", lw=0.8, zorder=6))
# panneaux solaires élevage
ax.add_patch(mpatches.Rectangle((LX+4.6, LY+17.6), 8.6, 3.2, fc="#E9E3D2", ec="#A29B8F", lw=0.9, zorder=6))
for xx in np.arange(LX+5.4, LX+12.2, 1.8):
    for yy in np.arange(LY+18.2, LY+20.3, 1.4):
        ax.add_patch(mpatches.Rectangle((xx, yy), 1.35, 0.85, fc=C_SOLAR, ec="#2E4A6E", lw=0.45, zorder=7))
label(LX+8.9, LY+21.7, "SOLAIRE\nELEVAGE", fs=5.2, c="#2E4A6E")
# haie séparative
for hx3 in np.arange(LX+13.6, LX+17.6, 0.9):
    ax.add_patch(mpatches.Circle((hx3, LY+17.8), 0.42, fc="#7FA95F", ec="none", zorder=6))
# clôture élevage
ax.plot([LX, LX+36], [LY+21.2, LY+21.2], color="#5c5340", lw=1.6, zorder=5)
ax.plot([LX+16.8, LX+16.8], [LY+21.2, LY+27.4], color="#5c5340", lw=1.6, zorder=5)
ax.plot([LX, LX+16.8], [LY+27.4, LY+27.4], color="#5c5340", lw=1.6, zorder=5)
ax.plot([LX, LX], [LY+21.2, LY+27.4], color="#5c5340", lw=1.6, zorder=5)
label(LX+8.4, LY+24.3, "ENCLOS\nEXTERIEUR", fs=5.0, c="#6a6250")
# route élevage
ax.add_patch(mpatches.Rectangle((94.6, LY-5), 4.0, 5.0, fc=C_ROAD, ec="#7A7771", lw=0.8, zorder=3))
ax.add_patch(mpatches.Rectangle((94.6, LY-5), 4.0, 5.0, fc="none", ec="#FFFFFF", lw=0.7, ls=(0,(4,3)), zorder=3))
ax.add_patch(mpatches.Rectangle((95.6, LY+1.2), 2.0, 3.0, fc=C_ROAD, ec="#7A7771", lw=0.8, zorder=3))
ax.add_patch(mpatches.Polygon([(96.0, LY+4.2), (97.6, LY+7.0), (94.6, LY+7.0), (94.6, LY+4.2)],
             fc=C_ASPH, ec="#7A7771", lw=0.8, zorder=3))

# ================= LEGENDE =================
legend_items = [
    (mpatches.Patch(fc="#9B978F"), "VOIRIE / CIRCULATION VEHICULES"),
    (mpatches.Patch(fc="#B9B2A6"), "DALLAGE PIETON / RETOURNEMENT"),
    (mpatches.Patch(fc="#CDE3BC"), "ESPACES VERTS / GAZON"),
    (mpatches.Patch(fc="#7FC4E8"), "PISCINE / JACUZZI"),
    (mpatches.Patch(fc="#76736C"), "BATIMENTS PRINCIPAUX"),
    (mpatches.Patch(fc="#D8CDB4"), "BATIMENTS TECHNIQUES / SERVICES"),
    (mpatches.Patch(fc="#3E5F8A"), "PANNEAUX SOLAIRES"),
    (mpatches.Patch(fc="#7FA95F"), "ARBRES / HAIES / PALMIERS"),
    (mpatches.Patch(fc="#4A4A4A"), "PORTAILS AUTOMATIQUES"),
]
handles = [h for h, _ in legend_items]; texts = [t for _, t in legend_items]
leg = ax.legend(handles, texts, loc="upper right", bbox_to_anchor=(0.995, 1.005),
                fontsize=7.2, frameon=True, framealpha=0.95, edgecolor="#9A9A9A",
                title="LEGENDE", title_fontsize=8)
leg.get_frame().set_linewidth(0.9)

# ---------- cartouche ----------
cart = mpatches.FancyBboxPatch((0.5, 87.5), 44.5, 10.6, boxstyle="round,pad=0.4",
                               fc="#FFFFFF", ec="#555555", lw=1.4, zorder=12)
ax.add_patch(cart)
ax.text(2.0, 96.3, "VILLA HORIZON - DOMAINE PRIVE CONTEMPORAIN", fontsize=11.5,
        color="#1B1B1B", weight="bold", zorder=13)
ax.text(2.0, 94.1, "PLAN MASSE DU DOMAINE - ECHELLE 1/500", fontsize=9.5,
        color="#333333", zorder=13)
ax.text(2.0, 92.2, "Terrain : 13 000 m2 (130 m x 100 m)  |  Emprise villa : 391 m2  |  Shon approx. : 1 150 m2",
        fontsize=7.6, color="#555555", zorder=13)
ax.text(2.0, 90.6, "Villa R+2  |  Garage 8 places  |  Piscine a debordement  |  Domaine d'elevage isole (lapins)",
        fontsize=7.6, color="#555555", zorder=13)
ax.text(2.0, 89.0, "Abomey-Calavi, Benin  |  Conception conceptuelle - a valider par architecte et ingenieurs locaux",
        fontsize=7.0, color="#777777", style="italic", zorder=13)

# ---------- dimensions principales ----------
dim(0, 98.6, 130, 98.6, 0, 2.3, "130,00 m", c="#4A4A4A")
dim(128.6, 0, 128.6, 100, 2.0, 0, "100,00 m", c="#4A4A4A", rot=90)
dim(28.6, 45.4, 51.4, 45.4, 0, 1.6, "23,00 m", c="#4A4A4A")
dim(28.6, 63.8, 28.6, 47.0, -2.6, 0, "17,00 m", c="#4A4A4A", rot=90)
dim(28.6, 7.4, 44.6, 7.4, 0, 1.6, "16,00 m", c="#4A4A4A")
dim(51.4, 34.5, 92, 34.5, 0, -3.2, "40,6 m  (zone d'elevage isolee)", c="#4A4A4A")

# ---------- flèche nord ----------
ax.add_patch(mpatches.FancyArrow(124.0, 88.0, 0, 6.5, width=0.7, head_width=2.6,
             head_length=2.4, fc="#222222", ec="none", zorder=12))
ax.text(124.0, 86.4, "N", fontsize=11, weight="bold", ha="center", zorder=12)

# ---------- roses de parcours ----------
ax.text(17.0, 62.0, "PARCOURS\nFAMILIAL", fontsize=5.6, color="#6a6a6a", ha="center", style="italic")
ax.annotate("", xy=(29.6, 55.5), xytext=(17, 61), arrowprops=dict(arrowstyle="-|>", color="#8a8a8a", lw=1.0))
ax.text(62.0, 30.0, "PARCOURS\nSERVICE", fontsize=5.6, color="#6a6a6a", ha="center", style="italic")
ax.annotate("", xy=(70.2, 12.0), xytext=(64, 27), arrowprops=dict(arrowstyle="-|>", color="#8a8a8a", lw=1.0))

plt.tight_layout(pad=0.5)
plt.savefig(os.path.join(_BASE, "01_plan_masse_domaine.png"), facecolor="#FFFFFF", bbox_inches="tight")
print("OK plan masse")
