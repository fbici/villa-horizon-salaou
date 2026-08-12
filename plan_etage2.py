# -*- coding: utf-8 -*-
"""
VILLA HORIZON - Plan 04/06 - PLAN DU DEUXIEME ETAGE (R+2)
Cinema - jeux - sport - salon panoramique - chambres 5,6,7
"""
# Chemin portable : les fichiers sont generes dans le dossier du script
import os
_BASE = os.path.dirname(os.path.abspath(__file__))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from plan_utils import (wall, rect, label, room_name, dim, door, window, glass,
                        stair_u, stair, toilet_fixture, lavabo, shower, bed, sofa,
                        table_rect, counter, wardrobe, elevator, north, title_block)

plt.rcParams["font.family"] = "DejaVu Sans"
W = wall

fig, ax = plt.subplots(figsize=(25, 25.5), dpi=130)
ax.set_aspect("equal"); ax.axis("off")
ax.set_xlim(-3.4, 27.8); ax.set_ylim(-23.2, 20.6)

# ---------- contexte exterieur ----------
rect(ax, 4.6, -3.6, 13.6, 3.6, fc="#EFE7D4", ec="#A79B82", lw=0.8, ls=(0, (4, 3)), z=1)
label(ax, 11.4, -1.8, "TERRASSE / PERGOLA (RDC)", fs=6.4, c="#8a6d3f", bold=True)
rect(ax, 4.6, -7.9, 13.6, 4.3, fc="#EDE0C0", ec="#C3B18C", lw=0.9, z=1)
rect(ax, 4.6, -12.2, 13.6, 4.3, fc="#8CCBE8", ec="#4C93BC", lw=1.4, z=2)
label(ax, 11.4, -10.1, "PISCINE A DEBORDEMENT", fs=7.2, c="#FFFFFF", bold=True)
# balcon filant (salon prive)
rect(ax, 7.4, -1.9, 5.8, 1.9, fc="#EFE7D4", ec="#A79B82", lw=1.0, ls=(0, (4, 3)), z=3)
label(ax, 10.3, -0.95, "BALCON FILANT", fs=5.2, c="#8a6d3f", bold=True)
ax.add_line(plt.Line2D([7.4, 13.2], [0, 0], lw=1.0, color="#5A5A5A", zorder=7, ls=(0, (5, 3))))
label(ax, 10.3, -0.25, "GARDE-CORPS VITRE", fs=4.2, c="#555555")

# trame
for gx in np.arange(0, 23.01, 1.0):
    ax.plot([gx, gx], [0, 17], color="#E4DFD2", lw=0.35, zorder=0)
for gy in np.arange(0, 17.01, 1.0):
    ax.plot([0, 23], [gy, gy], color="#E4DFD2", lw=0.35, zorder=0)

rect(ax, 0, 0, 23, 17, fc="#FBF7EE", ec="none", z=1)

def opening(x1, y1, x2, y2):
    ax.add_line(plt.Line2D([x1, x2], [y1, y2], lw=5.8, color="#FBF7EE", zorder=4))

# ================= MURS PERIPHERIQUES =================
# sud
W(ax, 0, 0, 2.2, 0); W(ax, 4.2, 0, 5.9, 0); W(ax, 6.9, 0, 7.4, 0)
W(ax, 13.2, 0, 15.0, 0); W(ax, 21.0, 0, 23, 0)
# est
W(ax, 23, 0, 23, 1.2); W(ax, 23, 3.2, 23, 5.6); W(ax, 23, 7.6, 23, 17)
# nord
W(ax, 0, 17, 2.6, 17); W(ax, 4.6, 17, 6.4, 17); W(ax, 8.2, 17, 10.2, 17)
W(ax, 12.2, 17, 23, 17)
# ouest
W(ax, 0, 0, 0, 1.0); W(ax, 0, 2.0, 0, 5.6); W(ax, 0, 6.8, 0, 9.6)
W(ax, 0, 10.8, 0, 14.2); W(ax, 0, 15.4, 0, 17)

# ================= CLOISONS =================
W(ax, 5.4, 0, 5.4, 2.0); W(ax, 5.4, 2.9, 5.4, 6.0); W(ax, 5.4, 6.9, 5.4, 10.6)
W(ax, 5.4, 11.5, 5.4, 14.6); W(ax, 5.4, 15.5, 5.4, 17)
W(ax, 7.4, 0, 7.4, 6.0); W(ax, 7.4, 6.9, 7.4, 8.6)
W(ax, 5.4, 8.6, 6.0, 8.6); W(ax, 6.9, 8.6, 9.0, 8.6); W(ax, 10.6, 8.6, 13.2, 8.6)
W(ax, 0, 4.6, 5.4, 4.6)
W(ax, 7.4, 4.6, 9.4, 4.6)                 # WC etage - sud
W(ax, 9.4, 4.6, 13.2, 4.6)                # rangement - sud
W(ax, 7.4, 4.6, 7.4, 6.0); W(ax, 7.4, 6.9, 7.4, 8.6)   # WC ouest
W(ax, 9.4, 4.6, 9.4, 6.0); W(ax, 9.4, 6.9, 9.4, 8.6)    # rangement ouest
W(ax, 5.4, 13.4, 7.0, 13.4); W(ax, 7.9, 13.4, 10.8, 13.4); W(ax, 11.7, 13.4, 13.2, 13.4)
W(ax, 9.2, 13.4, 9.2, 17)                 # etude / lounge
W(ax, 13.2, 13.4, 16.8, 13.4); W(ax, 17.7, 13.4, 23, 13.4)   # cinema - sud
W(ax, 13.2, 4.6, 13.2, 6.0); W(ax, 13.2, 6.9, 13.2, 10.6); W(ax, 13.2, 11.5, 13.2, 13.4)
W(ax, 13.2, 0, 13.2, 2.0); W(ax, 13.2, 2.9, 13.2, 4.6)      # sport - ouest
W(ax, 13.2, 4.6, 17.5, 4.6); W(ax, 19.5, 4.6, 23, 4.6)      # sport/jeux
W(ax, 13.2, 8.6, 17.5, 8.6); W(ax, 19.5, 8.6, 23, 8.6)      # jeux/palier
W(ax, 15.2, 8.6, 15.2, 10.6); W(ax, 15.2, 11.5, 15.2, 13.4) # bar - est
# ensuites chambres 5-6-7
W(ax, 1.6, 4.6, 1.6, 5.8); W(ax, 1.6, 6.6, 1.6, 8.6)
W(ax, 1.6, 8.6, 1.6, 10.0); W(ax, 1.6, 10.8, 1.6, 13.4)
W(ax, 1.6, 13.4, 1.6, 14.8); W(ax, 1.6, 15.6, 1.6, 17)
# WC sport
W(ax, 11.4, 0, 11.4, 4.2)

# ================= BAIES =================
glass(ax, 7.4, 0, 13.2, 0)
label(ax, 10.3, -3.0, "BAIE PANORAMIQUE SUD (suite du mur rideau - 3 niveaux)", fs=5.2, c="#2f4d68", bold=True)
window(ax, 2.2, 0, 4.2, 0)        # rangement general - sud
window(ax, 5.9, 0, 6.9, 0)        # couloir - sud
window(ax, 15.0, 0, 21.0, 0)      # salle de sport - sud
window(ax, 23, 1.2, 23, 3.2)      # sport - est
window(ax, 23, 5.6, 23, 7.6)      # jeux - est
window(ax, 0, 1.0, 0, 2.0)        # rangement - ouest
window(ax, 0, 5.6, 0, 6.8)        # CH7 sdb
window(ax, 0, 9.6, 0, 10.8)       # CH6 sdb
window(ax, 0, 14.2, 0, 15.4)      # CH5 sdb
window(ax, 2.6, 17, 4.6, 17)      # CH5 - nord
window(ax, 6.4, 17, 8.2, 17)      # etude - nord
window(ax, 10.2, 17, 12.2, 17)    # lounge - nord

# ================= PORTES =================
opening(5.4, 2.0, 5.4, 2.9); door(ax, 5.4, 2.0, 0.9, 90)         # rangement -> couloir
opening(5.4, 6.0, 5.4, 6.9); door(ax, 5.4, 6.0, 0.9, 90)         # CH7 -> couloir
opening(7.4, 6.0, 7.4, 6.9); door(ax, 7.4, 6.0, 0.9, 90)         # WC -> couloir
opening(9.4, 6.0, 9.4, 6.9); door(ax, 9.4, 6.0, 0.9, 90)         # rangement -> couloir
opening(6.0, 8.6, 6.9, 8.6); door(ax, 6.0, 8.6, 0.9, 0)          # couloir -> distribution
opening(9.0, 8.6, 10.6, 8.6); door(ax, 9.0, 8.6, 0.8, 0)          # salon prive -> distribution
opening(5.4, 10.6, 5.4, 11.5); door(ax, 5.4, 10.6, 0.9, 90)      # CH6 -> distribution
opening(5.4, 14.6, 5.4, 15.5); door(ax, 5.4, 14.6, 0.9, 90)      # CH5 -> distribution
opening(7.0, 13.4, 7.9, 13.4); door(ax, 7.0, 13.4, 0.9, 0)       # etude -> distribution
opening(10.8, 13.4, 11.7, 13.4); door(ax, 10.8, 13.4, 0.9, 0)    # lounge -> distribution
opening(16.8, 13.4, 17.7, 13.4); door(ax, 16.8, 13.4, 0.9, 0)    # cinema -> palier
opening(13.2, 6.0, 13.2, 6.9); door(ax, 13.2, 6.0, 0.9, 90)      # jeux -> rangement
opening(17.5, 8.6, 19.5, 8.6); door(ax, 17.5, 8.6, 0.9, 0)       # jeux -> palier
opening(17.5, 4.6, 19.5, 4.6); door(ax, 17.5, 4.6, 0.9, 0)       # sport <-> jeux
opening(13.2, 2.0, 13.2, 2.9); door(ax, 13.2, 2.0, 0.9, 90)      # WC sport -> salle
opening(13.2, 10.6, 13.2, 11.5); door(ax, 13.2, 10.6, 0.9, 90)   # distribution -> palier
opening(15.2, 10.6, 15.2, 11.5); door(ax, 15.2, 10.6, 0.9, 90)   # bar -> palier
opening(1.6, 5.8, 1.6, 6.6); door(ax, 1.6, 5.8, 0.8, 90)         # CH7 sdb
opening(1.6, 10.0, 1.6, 10.8); door(ax, 1.6, 10.0, 0.8, 90)      # CH6 sdb
opening(1.6, 14.8, 1.6, 15.6); door(ax, 1.6, 14.8, 0.8, 90)      # CH5 sdb

# ================= ESCALIER + ASCENSEUR =================
stair_u(ax, 16.2, 8.8, 3.6, 4.4, up="N", t="ESCALIER MONUMENTAL", fs=5.2)
label(ax, 18.0, 13.1, "ARRIVEE R+2", fs=4.8, c="#555555")
elevator(ax, 19.9, 8.8, 1.4, 2.2)

# ================= NOMS DES PIECES =================
room_name(ax, 2.7, 2.3, "RANGEMENT GENERAL", "25 m2")
room_name(ax, 6.4, 2.3, "COULOIR", "")
room_name(ax, 8.4, 2.3, "WC SPORT", "douches + casiers")
room_name(ax, 10.3, 4.3, "SALON PRIVE PANORAMIQUE", "50 m2 - vue jardin + piscine")
room_name(ax, 18.1, 2.3, "SALLE DE SPORT", "45 m2 - clim independante")
room_name(ax, 18.1, 6.6, "SALLE DE JEUX", "39 m2 - billard, jeux video")
room_name(ax, 2.7, 6.7, "CHAMBRE 7", "22 m2 + SDB")
room_name(ax, 8.4, 6.7, "WC", "etage")
room_name(ax, 11.3, 6.7, "RANGEMENT", "")
room_name(ax, 9.3, 11.2, "DISTRIBUTION - BIBLIOTHEQUE", "verrieres zenithales")
room_name(ax, 2.7, 11.0, "CHAMBRE 6", "26 m2 + SDB")
room_name(ax, 2.7, 15.2, "CHAMBRE 5", "19 m2 + SDB")
room_name(ax, 7.3, 15.2, "SALLE D'ETUDE", "bibliotheque")
room_name(ax, 11.2, 15.2, "LOUNGE PRIVE", "acces toit-terrasse")
room_name(ax, 14.2, 11.2, "BAR / KITCHENETTE", "")
room_name(ax, 18.1, 15.2, "SALLE DE CINEMA", "35 m2 - 10 places - insonorisee")

# ================= MOBILIER =================
# salon prive panoramique
sofa(ax, 7.9, 1.0, 2.6, 1.0); sofa(ax, 10.7, 1.0, 1.2, 1.0, rot=90)
table_rect(ax, 9.5, 1.5, 1.4, 0.8)
sofa(ax, 7.9, 6.4, 2.2, 0.9)
table_rect(ax, 10.5, 6.4, 0.8, 0.6)
rect(ax, 12.2, 6.2, 0.7, 2.0, fc="#EFE7D8", ec="#A6957A", lw=0.6, z=7)
label(ax, 12.55, 7.2, "TV", fs=4.2, c="#8a7b5c")
wardrobe(ax, 7.6, 8.1, 5.4, 0.5)
label(ax, 10.3, 8.35, "BIBLIOTHEQUE", fs=4.2, c="#8a7b5c")
# salle de sport
rect(ax, 14.0, 0.7, 2.2, 1.1, fc="#EFE7D8", ec="#A6957A", lw=0.7, z=7)
label(ax, 15.1, 1.25, "TAPIS", fs=4.4, c="#8a7b5c")
rect(ax, 16.9, 0.7, 1.6, 0.7, fc="#EFE7D8", ec="#A6957A", lw=0.7, z=7)
label(ax, 17.7, 1.05, "VELO", fs=4.4, c="#8a7b5c")
rect(ax, 18.9, 0.6, 1.3, 0.6, fc="#EFE7D8", ec="#A6957A", lw=0.7, z=7)
label(ax, 19.55, 0.9, "BANC", fs=4.4, c="#8a7b5c")
rect(ax, 20.6, 0.6, 1.4, 0.9, fc="#EFE7D8", ec="#A6957A", lw=0.7, z=7)
label(ax, 21.3, 1.05, "HALTERES", fs=4.4, c="#8a7b5c")
label(ax, 13.55, 1.0, "MIROIR", fs=4.2, c="#6b8ba0", rot=90)
# WC sport
shower(ax, 9.8, 2.6, 1.3, 1.3); shower(ax, 9.8, 0.6, 1.3, 1.3)
toilet_fixture(ax, 11.8, 2.5); lavabo(ax, 12.1, 0.7, 0.55)
label(ax, 10.45, 4.1, "CASIERS", fs=4.2, c="#8a7b5c")
# salle de jeux
rect(ax, 16.8, 6.7, 2.4, 1.2, fc="#EFE7D8", ec="#A6957A", lw=0.8, z=7)
label(ax, 18.0, 7.3, "BILLARD", fs=4.4, c="#8a7b5c")
rect(ax, 14.0, 6.6, 1.4, 0.9, fc="#EFE7D8", ec="#A6957A", lw=0.7, z=7)
label(ax, 14.7, 7.05, "BABY-FOOT", fs=4.0, c="#8a7b5c")
sofa(ax, 20.0, 6.8, 2.2, 0.9)
rect(ax, 22.0, 5.1, 0.8, 1.3, fc="#EFE7D8", ec="#A6957A", lw=0.6, z=7)
label(ax, 22.4, 6.05, "TV", fs=4.2, c="#8a7b5c", rot=90)
# cinema
rect(ax, 14.6, 16.4, 6.0, 0.5, fc="#2F3A4A", ec="#222222", lw=0.8, z=7)
label(ax, 17.6, 16.65, "ECRAN 4K", fs=4.4, c="#FFFFFF", bold=True)
sofa(ax, 14.4, 14.3, 6.0, 0.9); sofa(ax, 14.4, 15.5, 6.0, 0.9)
label(ax, 17.4, 15.05, "GRADINS 2 RANGEES - 10 FAUTEUILS", fs=4.4, c="#8a7b5c")
ax.add_patch(plt.Circle((13.7, 14.8), 0.25, fc="none", ec="#A6957A", lw=0.7, zorder=7))
ax.add_patch(plt.Circle((21.3, 14.8), 0.25, fc="none", ec="#A6957A", lw=0.7, zorder=7))
label(ax, 13.7, 14.2, "ENCEINTES", fs=3.8, c="#8a7b5c")
# bar / kitchenette
counter(ax, 13.4, 12.5, 1.7, 0.7)
ax.add_patch(plt.Circle((13.9, 12.0), 0.16, fc="none", ec="#A6957A", lw=0.6, zorder=7))
ax.add_patch(plt.Circle((14.6, 12.0), 0.16, fc="none", ec="#A6957A", lw=0.6, zorder=7))
rect(ax, 13.4, 8.8, 0.8, 0.7, fc="#FFFFFF", ec="#8F8F8F", lw=0.7, z=7)
label(ax, 13.8, 9.15, "FRIGO", fs=3.8, c="#8a7b5c")
# salle d'etude
table_rect(ax, 6.2, 15.0, 2.4, 1.1, chairs=6)
wardrobe(ax, 5.6, 14.0, 0.6, 2.6)
# lounge
sofa(ax, 9.6, 14.4, 1.7, 0.8); sofa(ax, 9.6, 15.5, 1.7, 0.8, rot=90)
table_rect(ax, 11.2, 15.4, 0.7, 0.5)
stair(ax, 12.1, 14.0, 1.0, 2.7, n=7, up="N", t="", fs=4)
label(ax, 12.6, 15.35, "ESCALIER EXT.", fs=3.8, c="#555555", rot=90)
label(ax, 11.9, 16.8, "TOIT-TERRASSE", fs=4.2, c="#555555", bold=True)
# chambres 5-6-7
bed(ax, 2.0, 14.6, 1.8, 2.0)
wardrobe(ax, 4.3, 13.6, 0.9, 2.4)
shower(ax, 0.2, 15.5, 1.2, 1.2); toilet_fixture(ax, 0.25, 13.7); lavabo(ax, 0.8, 13.7, 0.55)
bed(ax, 2.0, 9.9, 1.8, 2.0)
wardrobe(ax, 4.3, 8.9, 0.9, 2.4)
shower(ax, 0.2, 11.7, 1.2, 1.2); toilet_fixture(ax, 0.25, 9.0); lavabo(ax, 0.8, 9.0, 0.55)
bed(ax, 2.0, 5.9, 1.8, 2.0)
wardrobe(ax, 4.3, 4.9, 0.9, 2.4)
shower(ax, 0.2, 6.9, 1.2, 1.2); toilet_fixture(ax, 0.25, 4.9); lavabo(ax, 0.8, 4.9, 0.55)
# WC etage
toilet_fixture(ax, 8.1, 6.2); lavabo(ax, 8.7, 6.2, 0.55)
# rangement
rect(ax, 0.3, 0.6, 2.0, 1.2, fc="#EFE9DB", ec="#A6957A", lw=0.6, z=7)
rect(ax, 2.6, 0.6, 2.0, 1.2, fc="#EFE9DB", ec="#A6957A", lw=0.6, z=7)
label(ax, 2.7, 3.8, "ETAGERES / ARCHIVES", fs=4.4, c="#8a7b5c")
# distribution
counter(ax, 8.0, 11.6, 2.0, 0.6)
label(ax, 9.0, 12.2, "CONSOLE", fs=4.2, c="#8a7b5c")
ax.add_patch(plt.Circle((6.4, 11.0), 0.3, fc="#CFE3B8", ec="#7FA95F", lw=0.6, zorder=7))
ax.add_patch(plt.Circle((12.6, 11.0), 0.3, fc="#CFE3B8", ec="#7FA95F", lw=0.6, zorder=7))
label(ax, 9.3, 9.2, "VERRIERES ZENITHALES (voir plan toiture)", fs=4.8, c="#4a6b40")

# ================= COTES + HABILLAGE =================
dim(ax, 0, -20.2, 23, -20.2, "23,00 m", off=-2.2, c="#4A4A4A", fs=6.8)
dim(ax, 25.2, 0, 25.2, 17, "17,00 m", off=2.0, c="#4A4A4A", fs=6.8)
north(ax, 24.6, 2.2)
title_block(ax, 15.6, 17.3, 9.4, 3.3, "PLAN DU DEUXIEME ETAGE (R+2)",
            "ECH. 1/100", "Cinema | Jeux | Sport | Salon panoramique | Chambres 5-6-7")

plt.tight_layout(pad=0.4)
plt.savefig(os.path.join(_BASE, "04_plan_etage2.png"), facecolor="#FFFFFF", bbox_inches="tight")
print("OK plan R+2")
