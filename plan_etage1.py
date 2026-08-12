# -*- coding: utf-8 -*-
"""
VILLA HORIZON - Plan 03/06 - PLAN DU PREMIER ETAGE (R+1)
Suite parentale - bureau personnel - chambres 2,3,4 - mezzanine familiale
"""
# Chemin portable : les fichiers sont generes dans le dossier du script
import os
_BASE = os.path.dirname(os.path.abspath(__file__))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from plan_utils import (wall, rect, label, room_name, dim, door, door_double, window,
                        glass, stair_u, toilet_fixture, lavabo, vanity_double,
                        shower, bathtub, bed, sofa, table_rect, counter,
                        wardrobe, elevator, north, title_block)

plt.rcParams["font.family"] = "DejaVu Sans"
W = wall

fig, ax = plt.subplots(figsize=(25, 25.5), dpi=130)
ax.set_aspect("equal"); ax.axis("off")
ax.set_xlim(-3.4, 27.8); ax.set_ylim(-23.2, 20.6)

# ---------- contexte exterieur (rappel piscine/jardin) ----------
rect(ax, 4.6, -3.6, 13.6, 3.6, fc="#EFE7D4", ec="#A79B82", lw=0.8, ls=(0, (4, 3)), z=1)
label(ax, 11.4, -1.8, "TERRASSE / PERGOLA (RDC)", fs=6.4, c="#8a6d3f", bold=True)
rect(ax, 4.6, -7.9, 13.6, 4.3, fc="#EDE0C0", ec="#C3B18C", lw=0.9, z=1)
rect(ax, 4.6, -12.2, 13.6, 4.3, fc="#8CCBE8", ec="#4C93BC", lw=1.4, z=2)
label(ax, 11.4, -10.1, "PISCINE A DEBORDEMENT", fs=7.2, c="#FFFFFF", bold=True)
rect(ax, 19.6, -1.6, 3.4, 3.4, fc="#A9DCF2", ec="#5FA8CE", lw=1.2, z=2)
label(ax, 21.3, 0.1, "JACUZZI", fs=5.8, c="#2f6d92", bold=True)
label(ax, -0.6, -1.6, "CUISINE EXT.\n+ BBQ", fs=5.0, c="#5b5b5b")

# trame
for gx in np.arange(0, 23.01, 1.0):
    ax.plot([gx, gx], [0, 17], color="#E4DFD2", lw=0.35, zorder=0)
for gy in np.arange(0, 17.01, 1.0):
    ax.plot([0, 23], [gy, gy], color="#E4DFD2", lw=0.35, zorder=0)

rect(ax, 0, 0, 23, 17, fc="#FBF7EE", ec="none", z=1)

def opening(x1, y1, x2, y2):
    ax.add_line(plt.Line2D([x1, x2], [y1, y2], lw=5.8, color="#FBF7EE", zorder=4))

# ================= VIDES (doubles hauteurs) =================
rect(ax, 7.4, 0, 5.8, 8.6, fc="#DCE9F2", ec="#7FA0C0", lw=0.7, hatch="....", z=2, alpha=0.55)
rect(ax, 13.2, 4.6, 9.8, 8.8, fc="#DCE9F2", ec="#7FA0C0", lw=0.7, hatch="....", z=2, alpha=0.55)
label(ax, 10.3, 5.5, "VIDE SUR SALON PRINCIPAL", fs=6.8, c="#2f4d68", bold=True)
label(ax, 10.3, 4.4, "DOUBLE HAUTEUR 6,60 m", fs=5.6, c="#2f4d68")
label(ax, 18.1, 11.4, "VIDE SUR HALL MONUMENTAL", fs=6.8, c="#2f4d68", bold=True)
label(ax, 18.1, 10.3, "DOUBLE HAUTEUR 6,60 m", fs=5.6, c="#2f4d68")

# ================= MURS PERIPHERIQUES =================
# sud
W(ax, 0, 0, 2.2, 0); W(ax, 4.2, 0, 5.4, 0)
W(ax, 5.4, 0, 5.9, 0); W(ax, 6.9, 0, 7.4, 0)
W(ax, 7.4, 0, 8.0, 0); W(ax, 9.4, 0, 10.8, 0); W(ax, 12.2, 0, 13.2, 0)
W(ax, 13.2, 0, 23, 0)   # mezzanine (murs pleins + fenetres)
# est
W(ax, 23, 0, 23, 1.5); W(ax, 23, 3.5, 23, 4.6)
W(ax, 23, 4.6, 23, 6.2); W(ax, 23, 7.4, 23, 13.4)
W(ax, 23, 13.4, 23, 14.4); W(ax, 23, 16.0, 23, 17)
# nord
W(ax, 0, 17, 3, 17); W(ax, 9, 17, 13.2, 17)
W(ax, 13.2, 17, 14.4, 17); W(ax, 16.2, 17, 23, 17)
# ouest
W(ax, 0, 0, 0, 0.8); W(ax, 0, 1.8, 0, 5.0); W(ax, 0, 6.8, 0, 8.0)
W(ax, 0, 9.8, 0, 14.8); W(ax, 0, 16.0, 0, 17)

# ================= CLOISONS =================
W(ax, 5.4, 0, 5.4, 1.0); W(ax, 5.4, 1.9, 5.4, 2.8)          # chambre 4 - est
W(ax, 5.4, 2.8, 5.4, 6.6); W(ax, 5.4, 7.5, 5.4, 11)         # bureau - est
W(ax, 5.4, 11, 5.4, 13.4)                                    # penderie - est
W(ax, 0, 2.8, 5.4, 2.8)                                      # bureau - sud
W(ax, 0, 11, 1.0, 11); W(ax, 1.9, 11, 5.4, 11)               # penderie - sud
W(ax, 0, 13.4, 1.0, 13.4); W(ax, 1.9, 13.4, 6.6, 13.4)       # chambre parentale - sud
W(ax, 7.5, 13.4, 11.4, 13.4); W(ax, 12.3, 13.4, 13.2, 13.4)
W(ax, 9.6, 8.6, 9.6, 10.6); W(ax, 9.6, 11.5, 9.6, 13.4)      # sdb/dressing
W(ax, 5.4, 8.6, 6.0, 8.6); W(ax, 6.9, 8.6, 13.2, 8.6)        # sdb+dressing - sud
W(ax, 13.3, 13.4, 13.3, 17)                                  # parentale / chambres
W(ax, 13.3, 13.4, 14.6, 13.4); W(ax, 15.5, 13.4, 23, 13.4)   # chambres band - sud
W(ax, 16.8, 13.4, 16.8, 17)                                  # CH2 ensuite
W(ax, 19.6, 13.4, 19.6, 17)                                  # CH3 ensuite

# ================= BALCONS / BALAUSTRADES =================
# bord du vide - couloir (est)
ax.add_line(plt.Line2D([7.4, 7.4], [0, 8.6], lw=1.2, color="#5A5A5A", zorder=7, ls=(0, (5, 3))))
# bord du vide - dressing (est)
ax.add_line(plt.Line2D([13.2, 13.2], [8.6, 13.4], lw=1.2, color="#5A5A5A", zorder=7, ls=(0, (5, 3))))
# mezzanine - balustrade nord
ax.add_line(plt.Line2D([13.2, 17.9], [4.6, 4.6], lw=1.2, color="#5A5A5A", zorder=7, ls=(0, (5, 3))))
ax.add_line(plt.Line2D([18.9, 23], [4.6, 4.6], lw=1.2, color="#5A5A5A", zorder=7, ls=(0, (5, 3))))
label(ax, 16.0, 4.15, "GARDE-CORPS VITRE", fs=4.6, c="#555555")
label(ax, 21.0, 4.15, "GARDE-CORPS VITRE", fs=4.6, c="#555555")

# ================= PASSERELLE VERRIERE =================
rect(ax, 17.9, 4.6, 1.0, 8.6, fc="#FFFFFF", ec="#7FA0C0", lw=0.8, z=3)
ax.add_line(plt.Line2D([17.9, 17.9], [4.6, 13.2], lw=1.0, color="#5A5A5A", zorder=7))
ax.add_line(plt.Line2D([18.9, 18.9], [4.6, 13.2], lw=1.0, color="#5A5A5A", zorder=7))
label(ax, 18.4, 8.9, "PASSERELLE\nVERRIERE", fs=4.8, c="#2f4d68", bold=True, rot=90)

# ================= ESCALIER + ASCENSEUR =================
stair_u(ax, 16.2, 8.8, 3.6, 4.4, up="N", t="ESCALIER MONUMENTAL", fs=5.2)
# palier d'arrivee R+1 (dalle sur le vide)
rect(ax, 14.2, 12.6, 7.2, 0.65, fc="#F4EFE3", ec="#8F8F8F", lw=0.8, z=3)
label(ax, 17.8, 12.92, "PALIER D'ARRIVEE", fs=4.8, c="#555555")
elevator(ax, 19.9, 8.8, 1.4, 2.2)

# ================= BAIES =================
window(ax, 8.0, 0, 9.4, 0)                        # SDB parentale - fenetre haute
window(ax, 10.8, 0, 12.2, 0)                      # dressing - fenetre haute
label(ax, 10.3, -0.9, "FACADE SUD R+1 : MURS PLEINS + FENETRES (le vitrage s'arrete au RDC)",
      fs=5.0, c="#2f4d68", bold=True)
window(ax, 14.2, 0, 16.2, 0)                      # mezzanine - fenetres
window(ax, 17.6, 0, 19.4, 0)
window(ax, 20.8, 0, 22.2, 0)
window(ax, 23, 6.2, 23, 7.4)                      # fenetre haute sur hall
label(ax, 24.6, 6.8, "FENETRE HAUTE\nSUR HALL", fs=4.6, c="#2f4d68", bold=True, rot=90)
window(ax, 0, 0.8, 0, 1.8)                       # CH4 sdb
window(ax, 0, 5.0, 0, 6.8)                       # bureau
window(ax, 0, 8.0, 0, 9.8)                       # bureau
window(ax, 0, 14.8, 0, 16.0)                     # chambre parentale
window(ax, 2.2, 0, 4.2, 0)                       # CH4 - sud
window(ax, 5.9, 0, 6.9, 0)                       # couloir - sud
window(ax, 23, 1.5, 23, 3.5)                     # mezzanine - est
window(ax, 3, 17, 9, 17)                         # chambre parentale - nord
window(ax, 14.4, 17, 16.2, 17)                   # CH2 - nord
window(ax, 23, 14.4, 23, 16.0)                   # CH3 - est

# ================= PORTES =================
opening(5.4, 1.0, 5.4, 1.9); door(ax, 5.4, 1.0, 0.9, 90)        # couloir -> CH4
opening(5.4, 6.6, 5.4, 7.5); door(ax, 5.4, 6.6, 0.9, 90)        # couloir -> bureau
opening(6.0, 8.6, 6.9, 8.6); door(ax, 6.0, 8.6, 0.9, 0)         # couloir -> SDB
opening(1.0, 11, 1.9, 11); door(ax, 1.0, 11, 0.9, 0)            # bureau -> penderie
opening(1.0, 13.4, 1.9, 13.4); door(ax, 1.0, 13.4, 0.9, 0)      # penderie -> chambre parentale
opening(6.6, 13.4, 7.5, 13.4); door(ax, 6.6, 13.4, 0.9, 0)      # SDB -> chambre parentale
opening(11.4, 13.4, 12.3, 13.4); door(ax, 11.4, 13.4, 0.9, 0)   # dressing -> chambre parentale
opening(9.6, 10.6, 9.6, 11.5); door(ax, 9.6, 10.6, 0.9, 90)     # SDB <-> dressing
opening(14.6, 13.4, 15.5, 13.4); door(ax, 14.6, 13.4, 0.9, 0)   # CH2 -> palier escalier
opening(20.2, 13.4, 21.1, 13.4); door(ax, 20.2, 13.4, 0.9, 0)   # CH3 -> palier escalier
opening(16.8, 14.4, 16.8, 15.3); door(ax, 16.8, 14.4, 0.9, 90)  # CH2 ensuite
opening(19.6, 14.4, 19.6, 15.3); door(ax, 19.6, 14.4, 0.9, 90)  # CH3 ensuite

# ================= NOMS DES PIECES =================
room_name(ax, 2.7, 1.4, "CHAMBRE 4", "15 m2 + SDB")
room_name(ax, 6.4, 4.3, "COULOIR", "balcon sur vide")
room_name(ax, 2.7, 6.9, "BUREAU PERSONNEL", "44 m2 - LE STUDIO VIRAL")
label(ax, 2.7, 4.35, "LE STUDIO VIRAL", fs=9.5, c="#8a5a1f", bold=True)
label(ax, 2.7, 3.85, "dev web & mobile - animation 3D - ebooks", fs=4.8, c="#8a5a1f")
room_name(ax, 2.7, 12.2, "DRESSING D'APPOINT", "penderie lineaire")
room_name(ax, 7.5, 11.2, "SDB PARENTALE", "20 m2 - double vasque")
room_name(ax, 11.4, 11.0, "DRESSING", "17 m2 - ilot central")
room_name(ax, 6.6, 15.4, "CHAMBRE PARENTALE", "47 m2 - salon prive integre")
room_name(ax, 15.1, 15.4, "CHAMBRE 2", "16 m2 + SDB")
room_name(ax, 21.1, 15.4, "CHAMBRE 3", "14 m2 + SDB")
room_name(ax, 18.1, 2.2, "MEZZANINE - SALON FAMILIAL ETAGE", "45 m2 - bibliotheque")
label(ax, 18.4, 0.6, "acces par passerelle verriere", fs=5.0, c="#666666")

# ================= MOBILIER =================
# chambre parentale
bed(ax, 1.6, 14.0, 2.6, 2.2)
label(ax, 2.9, 14.8, "LIT KING 200", fs=4.6, c="#8a7b5c")
counter(ax, 0.9, 14.2, 0.5, 0.5); counter(ax, 4.5, 14.2, 0.5, 0.5)
sofa(ax, 6.2, 14.0, 2.0, 0.9); sofa(ax, 8.5, 14.0, 1.2, 0.9, rot=90)
table_rect(ax, 7.4, 14.4, 0.8, 0.6)
label(ax, 7.2, 15.6, "COIN SALON PRIVE", fs=4.6, c="#8a7b5c")
counter(ax, 11.6, 15.8, 1.3, 0.6)
label(ax, 12.25, 16.4, "BUREAU D'APPOINT", fs=4.2, c="#8a7b5c")
rect(ax, 12.6, 14.4, 0.4, 1.2, fc="#EFE7D8", ec="#A6957A", lw=0.6, z=7)
label(ax, 12.8, 15.4, "TV", fs=4.2, c="#8a7b5c", rot=90)
# SDB parentale
vanity_double(ax, 5.6, 8.9, 1.8, 0.55)
label(ax, 6.5, 9.5, "DOUBLE VASQUE", fs=4.4, c="#6b8ba0")
shower(ax, 5.7, 10.1, 1.6, 1.8)
label(ax, 6.5, 11.0, "GRANDE DOUCHE", fs=4.4, c="#6b8ba0")
bathtub(ax, 7.9, 12.3, 1.5, 0.85)
label(ax, 8.65, 12.72, "BAIGNOIRE ILOT", fs=4.4, c="#6b8ba0")
rect(ax, 8.1, 8.9, 1.3, 1.5, fc="#FBF7EE", ec="#6E96B5", lw=0.8, z=6)
toilet_fixture(ax, 8.35, 9.35)
label(ax, 8.75, 10.6, "WC SEPARE", fs=4.2, c="#6b8ba0")
opening(8.1, 9.2, 8.1, 10.0); door(ax, 8.1, 9.2, 0.7, 90)
# dressing
wardrobe(ax, 9.75, 8.75, 3.3, 0.6)
wardrobe(ax, 9.75, 12.8, 3.3, 0.6)
wardrobe(ax, 9.75, 9.55, 0.6, 3.05)
rect(ax, 10.9, 10.4, 1.2, 1.4, fc="#EFE9DB", ec="#A6957A", lw=0.7, z=7)
label(ax, 11.5, 11.1, "ILOT\nTIROIRS", fs=4.2, c="#8a7b5c")
# bureau - LE STUDIO VIRAL
table_rect(ax, 1.6, 5.2, 2.0, 1.1)
label(ax, 2.6, 5.75, "GRAND BUREAU\n(2 ECRANS)", fs=4.0, c="#8a7b5c")
counter(ax, 3.9, 5.4, 0.9, 0.9)
label(ax, 4.35, 5.85, "FAUTEUIL\nERGONOMIQUE", fs=3.6, c="#8a7b5c")
counter(ax, 0.25, 5.4, 1.0, 0.9)
label(ax, 0.75, 5.85, "TABLETTE\nGRAPHIQUE 3D", fs=3.6, c="#8a7b5c")
table_rect(ax, 0.8, 7.2, 2.8, 1.3, chairs=8)
label(ax, 2.2, 8.9, "ESPACE REUNION / VISIO", fs=4.2, c="#8a7b5c")
wardrobe(ax, 0.2, 3.0, 5.0, 0.6)
label(ax, 2.7, 3.6, "BIBLIOTHEQUE + EBOOKS", fs=4.2, c="#8a7b5c")
rect(ax, 4.75, 4.9, 0.5, 1.9, fc="#EFE7D8", ec="#A6957A", lw=0.6, z=7)
label(ax, 5.0, 5.85, "STATION DEV\n4 ECRANS", fs=3.6, c="#8a7b5c", rot=90)
counter(ax, 0.2, 9.9, 2.4, 0.6)
label(ax, 1.4, 10.5, "RANGEMENTS / BACKUP", fs=4.0, c="#8a7b5c")
# penderie
wardrobe(ax, 0.2, 11.2, 5.0, 0.55)
wardrobe(ax, 0.2, 12.7, 5.0, 0.55)
# chambre 4
bed(ax, 1.9, 0.4, 1.9, 2.0)
wardrobe(ax, 4.2, 0.2, 1.0, 2.4)
shower(ax, 0.15, 1.4, 1.1, 1.2)
toilet_fixture(ax, 0.3, 0.15)
lavabo(ax, 0.85, 0.15, 0.55)
# CH2
bed(ax, 13.8, 14.7, 1.8, 2.0)
wardrobe(ax, 16.0, 13.6, 0.55, 2.4)
shower(ax, 16.95, 15.5, 1.1, 1.2)
toilet_fixture(ax, 17.05, 13.75)
lavabo(ax, 17.35, 13.75, 0.55)
# CH3
bed(ax, 19.9, 14.7, 1.8, 2.0)
counter(ax, 22.3, 13.8, 0.6, 1.1)
shower(ax, 18.35, 15.5, 1.1, 1.2)
toilet_fixture(ax, 18.45, 13.75)
lavabo(ax, 18.75, 13.75, 0.55)
# mezzanine
wardrobe(ax, 13.35, 0.2, 0.6, 4.2)
label(ax, 13.95, 2.3, "BIBLIOTHEQUE", fs=4.4, c="#8a7b5c", rot=90)
sofa(ax, 15.8, 1.0, 2.2, 0.9)
sofa(ax, 19.6, 1.0, 2.2, 0.9)
table_rect(ax, 17.4, 1.3, 1.4, 0.8)
sofa(ax, 20.0, 2.6, 2.2, 0.9, rot=90)
label(ax, 18.1, 3.2, "SALON FAMILIAL", fs=4.6, c="#8a7b5c")

# ================= COTES + HABILLAGE =================
dim(ax, 0, -20.2, 23, -20.2, "23,00 m", off=-2.2, c="#4A4A4A", fs=6.8)
dim(ax, 25.2, 0, 25.2, 17, "17,00 m", off=2.0, c="#4A4A4A", fs=6.8)
north(ax, 24.6, 2.2)
title_block(ax, 15.6, 17.3, 9.4, 3.3, "PLAN DU PREMIER ETAGE (R+1)",
            "ECH. 1/100", "Suite parentale | Bureau | Chambres 2-3-4 | Mezzanine")

plt.tight_layout(pad=0.4)
plt.savefig(os.path.join(_BASE, "03_plan_etage1.png"), facecolor="#FFFFFF", bbox_inches="tight")
print("OK plan R+1")
