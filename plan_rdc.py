# -*- coding: utf-8 -*-
"""
VILLA HORIZON - Plan 02/06 - PLAN DU REZ-DE-CHAUSSEE
Villa 23,0 m x 17,0 m + garage 16,0 m x 13,2 m + terrasse/piscine (contexte)
"""
# Chemin portable : les fichiers sont generes dans le dossier du script
import os
_BASE = os.path.dirname(os.path.abspath(__file__))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from plan_utils import (wall, rect, label, room_name, dim, door, door_double, window,
                        glass, stair, stair_u, toilet_fixture, lavabo, vanity_double,
                        shower, bathtub, bed, sofa, table_rect, island_kitchen, counter,
                        wardrobe, elevator, parking_spot, north, title_block)

plt.rcParams["font.family"] = "DejaVu Sans"
WALL = "#3A3A3A"

fig, ax = plt.subplots(figsize=(25, 25.5), dpi=130)
ax.set_aspect("equal"); ax.axis("off")
ax.set_xlim(-3.4, 27.8); ax.set_ylim(-41.2, 20.6)

# =========================== CONTEXTE EXTERIEUR ===========================
# terrasse / pergola
rect(ax, 4.6, -3.6, 13.6, 3.6, fc="#E8DFC8", ec="#A79B82", lw=0.8, ls=(0, (4, 3)), z=1)
for sx in np.arange(5.2, 17.8, 1.05):
    ax.plot([sx, sx], [-3.6, 0], color="#CBB794", lw=0.5, zorder=1)
label(ax, 11.4, -1.8, "TERRASSE / PERGOLA BOIS-METAL\n(BRISE-SOLEIL)", fs=6.4, c="#8a6d3f", bold=True)
# plage piscine
rect(ax, 4.6, -7.9, 13.6, 4.3, fc="#EDE0C0", ec="#C3B18C", lw=0.9, z=1)
label(ax, 11.4, -6.3, "PLAGE DE PISCINE - TRANSATS", fs=6.4, c="#8a7344", bold=True)
# bassin
rect(ax, 4.6, -12.2, 13.6, 4.3, fc="#8CCBE8", ec="#4C93BC", lw=1.4, z=2)
label(ax, 11.4, -10.1, "PISCINE A DEBORDEMENT", fs=7.2, c="#FFFFFF", bold=True)
label(ax, 11.4, -11.1, "13,6 m x 4,3 m - LED immergees", fs=5.8, c="#EAF6FC")
# jacuzzi + pool house
rect(ax, 19.6, -1.6, 3.4, 3.4, fc="#A9DCF2", ec="#5FA8CE", lw=1.2, z=2)
label(ax, 21.3, 0.1, "JACUZZI", fs=5.8, c="#2f6d92", bold=True)
rect(ax, 19.6, -5.6, 3.4, 3.6, fc="#E8DFC8", ec="#9A8F7C", lw=1.0, z=2)
label(ax, 21.3, -3.8, "POOL HOUSE\n+BAR EXT.", fs=5.2, c="#5b5b5b")
# cuisine exterieure + barbecue
rect(ax, -2.2, -3.2, 3.2, 3.2, fc="#E8DFC8", ec="#9A8F7C", lw=1.0, z=2)
label(ax, -0.6, -1.6, "CUISINE\nEXT. + BBQ", fs=5.2, c="#5b5b5b")
# douche exterieure
ax.add_patch(plt.Circle((18.6, -1.9), 0.45, fc="#D8E9F5", ec="#5FA8CE", lw=0.9, zorder=2))
label(ax, 18.6, -2.9, "DOUCHE", fs=4.6, c="#4b718c")

# =========================== VILLA - ENVELOPPE ===========================
# trame de fond
for gx in np.arange(0, 23.01, 1.0):
    ax.plot([gx, gx], [0, 17], color="#E4DFD2", lw=0.35, zorder=0)
for gy in np.arange(0, 17.01, 1.0):
    ax.plot([0, 23], [gy, gy], color="#E4DFD2", lw=0.35, zorder=0)

rect(ax, 0, 0, 23, 17, fc="#FBF7EE", ec="none", z=1)

def opening(ax, x1, y1, x2, y2):
    ax.add_line(plt.Line2D([x1, x2], [y1, y2], lw=5.8, color="#FBF7EE", zorder=4))

# ---- murs peripheriques (segments pleins) ----
W = wall
# sud
W(ax, 0, 0, 1.7, 0); W(ax, 5.0, 0, 7.4, 0); W(ax, 13.2, 0, 15.5, 0); W(ax, 21.5, 0, 23, 0)
# est
W(ax, 23, 0, 23, 1.5); W(ax, 23, 3.5, 23, 5.8); W(ax, 23, 7.4, 23, 14.2); W(ax, 23, 16.2, 23, 17)
# nord
W(ax, 0, 17, 6.8, 17); W(ax, 8.8, 17, 10.6, 17); W(ax, 12.2, 17, 23, 17)
# ouest
W(ax, 0, 0, 0, 2.2); W(ax, 0, 3.2, 0, 4.2); W(ax, 0, 5.5, 0, 6.5); W(ax, 0, 7.3, 0, 8.4)
W(ax, 0, 9.4, 0, 12.0); W(ax, 0, 13.0, 0, 14.8); W(ax, 0, 15.9, 0, 17)

# ---- cloisons interieures ----
W(ax, 5.4, 0, 5.4, 1.4); W(ax, 5.4, 2.3, 5.4, 4.2)
W(ax, 7.4, 0, 7.4, 1.8); W(ax, 7.4, 2.7, 7.4, 6.0); W(ax, 7.4, 6.9, 7.4, 8.6)
W(ax, 5.4, 4.2, 5.4, 17)
W(ax, 2.7, 4.2, 2.7, 4.7); W(ax, 2.7, 5.5, 2.7, 6.0)
W(ax, 2.7, 6.0, 2.7, 6.5); W(ax, 2.7, 7.3, 2.7, 7.8)
W(ax, 2.7, 13.4, 2.7, 14.6); W(ax, 2.7, 15.4, 2.7, 17)
W(ax, 0, 4.2, 5.4, 4.2)
W(ax, 5.4, 4.2, 6.0, 4.2); W(ax, 6.9, 4.2, 7.4, 4.2)
W(ax, 0, 6.0, 1.0, 6.0); W(ax, 1.8, 6.0, 5.4, 6.0)
W(ax, 0, 7.8, 1.0, 7.8); W(ax, 1.8, 7.8, 5.4, 7.8)
W(ax, 0, 9.8, 1.0, 9.8); W(ax, 1.8, 9.8, 2.7, 9.8)
W(ax, 0, 11.4, 1.0, 11.4); W(ax, 1.8, 11.4, 5.4, 11.4)
W(ax, 5.4, 13.4, 7.0, 13.4); W(ax, 7.9, 13.4, 9.6, 13.4)
W(ax, 9.6, 13.4, 10.8, 13.4); W(ax, 11.7, 13.4, 13.2, 13.4)
W(ax, 0, 13.4, 1.0, 13.4); W(ax, 1.8, 13.4, 2.7, 13.4)
W(ax, 2.7, 13.4, 3.6, 13.4); W(ax, 4.4, 13.4, 5.4, 13.4)
W(ax, 13.2, 13.4, 20.5, 13.4); W(ax, 22.5, 13.4, 23, 13.4)
W(ax, 13.2, 0, 13.2, 1.8); W(ax, 13.2, 2.7, 13.2, 5.6); W(ax, 13.2, 6.5, 13.2, 8.6)
W(ax, 13.3, 13.4, 13.3, 14.6); W(ax, 13.3, 15.4, 13.3, 17)
W(ax, 5.4, 8.6, 6.8, 8.6); W(ax, 7.7, 8.6, 9.6, 8.6)
W(ax, 9.6, 8.6, 13.2, 8.6)
W(ax, 13.2, 4.6, 17.5, 4.6); W(ax, 19.5, 4.6, 23, 4.6)
W(ax, 20.6, 11.4, 23, 11.4)
W(ax, 20.6, 11.4, 20.6, 12.0); W(ax, 20.6, 12.9, 20.6, 13.4)
W(ax, 1.7, 0, 1.7, 1.6); W(ax, 1.7, 2.4, 1.7, 4.2)
W(ax, 3.9, 0, 3.9, 0.9); W(ax, 3.9, 1.7, 3.9, 2.4)
W(ax, 1.7, 2.4, 3.9, 2.4)

# ---- ouvertures : baies vitrees ----
glass(ax, 1.7, 0, 5.0, 0)           # suite invites - sud
glass(ax, 7.4, 0, 13.2, 0)          # salon principal - mur rideau sud
glass(ax, 15.5, 0, 21.5, 0)         # salon familial - sud
# fenetres
window(ax, 0, 2.2, 0, 3.2)          # SDB suite invites
window(ax, 23, 1.5, 23, 3.5)        # salon familial - est
window(ax, 0, 6.5, 0, 7.3)          # local technique
window(ax, 0, 8.4, 0, 9.4)          # buanderie
window(ax, 0, 12.0, 0, 13.0)        # arriere-cuisine
window(ax, 0, 14.8, 0, 15.9)        # local personnel
window(ax, 6.8, 17, 8.8, 17)        # cuisine
window(ax, 10.6, 17, 12.2, 17)      # salon de reception
window(ax, 23, 14.2, 23, 16.2)      # salle a manger

# ---- portes ----
opening(ax, 5.4, 1.4, 5.4, 2.3);  door(ax, 5.4, 1.4, 0.9, 90)      # suite invites -> sas
opening(ax, 7.4, 1.8, 7.4, 2.7);  door(ax, 7.4, 1.8, 0.9, 90)      # sas -> salon principal
opening(ax, 6.0, 4.2, 6.9, 4.2);  door(ax, 6.0, 4.2, 0.9, 0)       # sas -> vestiaire invites
opening(ax, 7.4, 6.0, 7.4, 6.9);  door(ax, 7.4, 6.0, 0.9, 90)      # vestiaire -> salon principal
opening(ax, 0, 4.7, 0, 5.5);      door(ax, 0, 5.5, 0.9, 90)        # sas de service - porte exterieure
opening(ax, 1.0, 6.0, 1.8, 6.0);  door(ax, 1.0, 6.0, 0.8, 0)       # sas -> local technique
opening(ax, 2.7, 4.7, 2.7, 5.5);  door(ax, 2.7, 4.7, 0.8, 90)      # rangement -> sas
opening(ax, 2.7, 6.5, 2.7, 7.3);  door(ax, 2.7, 6.5, 0.8, 90)      # vestiaire personnel
opening(ax, 1.0, 7.8, 1.8, 7.8);  door(ax, 1.0, 7.8, 0.8, 0)       # local technique -> buanderie
opening(ax, 1.0, 9.8, 1.8, 9.8);  door(ax, 1.0, 9.8, 0.8, 0)       # buanderie -> cellier
opening(ax, 1.0, 11.4, 1.8, 11.4); door(ax, 1.0, 11.4, 0.8, 0)     # cellier -> arriere-cuisine
opening(ax, 5.4, 12.0, 5.4, 12.9); door(ax, 5.4, 12.0, 0.9, 90)    # arriere-cuisine -> pantry
opening(ax, 7.0, 13.4, 7.9, 13.4); door(ax, 7.0, 13.4, 0.9, 0)     # pantry -> cuisine
opening(ax, 6.8, 8.6, 7.7, 8.6);  door(ax, 6.8, 8.6, 0.9, 0)       # salon principal -> pantry
opening(ax, 9.6, 11.8, 9.6, 12.6); door(ax, 9.6, 11.8, 0.9, 90)    # pantry -> vestibule
opening(ax, 10.8, 13.4, 11.7, 13.4); door(ax, 10.8, 13.4, 0.9, 0)  # salon reception -> vestibule
opening(ax, 13.2, 1.8, 13.2, 2.7); door(ax, 13.2, 1.8, 0.9, 90)    # salon familial <-> principal
opening(ax, 13.2, 5.6, 13.2, 6.5); door(ax, 13.2, 6.5, 0.9, 90)    # hall -> salon principal
opening(ax, 17.5, 4.6, 19.5, 4.6); door_double(ax, 19.5, 4.6, 0.9, 0)  # hall <-> salon familial
opening(ax, 20.5, 13.4, 22.5, 13.4); door_double(ax, 22.5, 13.4, 0.9, 0)  # vestibule <-> salle a manger
opening(ax, 13.3, 14.6, 13.3, 15.4); door(ax, 13.3, 14.6, 0.9, 90)  # salle a manger -> salon reception
opening(ax, 20.6, 12.0, 20.6, 12.9); door(ax, 20.6, 12.0, 0.9, 90)  # WC visiteurs
opening(ax, 1.7, 1.6, 1.7, 2.4);   door(ax, 1.7, 1.6, 0.8, 90)     # suite : SDB
opening(ax, 3.9, 0.9, 3.9, 1.7);   door(ax, 3.9, 0.9, 0.8, 90)     # suite : dressing
opening(ax, 23, 5.8, 23, 7.4);     door_double(ax, 23, 7.4, 0.9, 180)  # ENTREE PRINCIPALE
opening(ax, 1.0, 13.4, 1.8, 13.4); door(ax, 1.0, 13.4, 0.8, 0)     # arriere-cuisine -> personnel
opening(ax, 3.6, 13.4, 4.4, 13.4); door(ax, 3.6, 13.4, 0.8, 0)     # arriere-cuisine -> stock
opening(ax, 2.7, 14.6, 2.7, 15.4); door(ax, 2.7, 14.6, 0.8, 90)    # personnel <-> stock

# ---- doubles hauteurs (hachures + note) ----
for (dx, dy, dw, dh) in [(7.4, 0, 5.8, 8.6), (13.2, 4.6, 9.8, 4.0), (9.6, 8.6, 13.4, 4.8)]:
    rect(ax, dx, dy, dw, dh, fc="#DCE9F2", ec="#7FA0C0", lw=0.7, hatch="....", z=2, alpha=0.55)
label(ax, 10.3, 0.4, "DOUBLE HAUTEUR 6,60 m", fs=6.4, c="#2f4d68", bold=True)
label(ax, 18.1, 4.9, "DOUBLE HAUTEUR 6,60 m", fs=6.4, c="#2f4d68", bold=True)
label(ax, 16.3, 9.0, "HALL DE RECEPTION - DOUBLE HAUTEUR", fs=6.2, c="#2f4d68", bold=True)

# ---- escalier monumental ----
stair_u(ax, 16.2, 8.8, 3.6, 4.4, up="N", t="ESCALIER MONUMENTAL", fs=5.2)
elevator(ax, 19.9, 8.8, 1.4, 2.2)

# =========================== NOMS DES PIECES ===========================
room_name(ax, 3.6, 3.4, "SUITE INVITES", "chambre + SDB + dressing")
room_name(ax, 10.3, 7.2, "SALON PRINCIPAL", "50 m2 - mur rideau sud")
room_name(ax, 18.1, 2.3, "SALON FAMILIAL", "45 m2 - vue jardin")
room_name(ax, 18.1, 6.6, "HALL MONUMENTAL", "double hauteur")
room_name(ax, 14.5, 12.6, "VESTIBULE + ESCALIER", "")
room_name(ax, 18.2, 15.2, "SALLE A MANGER", "35 m2 - 12 convives")
room_name(ax, 7.5, 16.4, "CUISINE", "15 m2 + ilot central")
room_name(ax, 11.4, 16.4, "SALON DE RECEPTION", "13,7 m2 - prive")
room_name(ax, 7.5, 11.2, "PANTRY / OFFICE", "service")
room_name(ax, 2.7, 15.2, "PERSONNEL", "")
room_name(ax, 4.05, 15.2, "STOCK", "")
room_name(ax, 2.7, 12.7, "ARRIERE-CUISINE", "garde-manger")
room_name(ax, 1.35, 8.9, "BUANDERIE", "")
room_name(ax, 4.05, 9.7, "CELLIER", "")
room_name(ax, 1.35, 6.9, "LOCAL TECH.", "smart home")
room_name(ax, 4.05, 6.9, "VESTIAIRE PERS.", "+ WC + douche")
room_name(ax, 1.35, 5.1, "SAS SERVICE", "")
room_name(ax, 4.05, 5.1, "RANGEMENT", "")
room_name(ax, 6.4, 3.5, "SAS", "invites")
room_name(ax, 6.4, 6.8, "VESTIAIRE", "invites")
room_name(ax, 21.8, 12.4, "WC", "visiteurs")

# =========================== MOBILIER ===========================
# suite invites
shower(ax, 0.3, 3.0, 1.1, 1.1)
toilet_fixture(ax, 0.3, 0.35)
lavabo(ax, 0.75, 0.35, 0.7)
bed(ax, 2.4, 0.6, 1.9, 2.0)
wardrobe(ax, 1.9, 2.6, 2.2, 1.4)
label(ax, 4.4, 1.15, "LIT 160", fs=4.8, c="#8a7b5c")
# salon principal
sofa(ax, 8.3, 1.1, 2.6, 1.0); sofa(ax, 11.1, 1.1, 1.4, 1.0, rot=90)
sofa(ax, 10.6, 2.3, 1.4, 1.0, rot=90)
table_rect(ax, 9.4, 1.5, 1.6, 0.9, chairs=0)
label(ax, 10.2, 2.15, "ESPACE CANAPE (VUE PISCINE)", fs=4.6, c="#8a7b5c")
# GRAND ECRAN MURAL + COIN TELEVISION (mur nord)
rect(ax, 8.9, 8.12, 2.5, 0.48, fc="#3A4A5A", ec="#222222", lw=0.8, z=7)
label(ax, 10.15, 8.36, "GRAND ECRAN MURAL 85\"", fs=4.6, c="#FFFFFF", bold=True)
sofa(ax, 8.6, 6.05, 2.2, 0.9)
table_rect(ax, 9.0, 7.1, 1.2, 0.6)
label(ax, 9.6, 6.8, "COIN TELEVISION", fs=4.6, c="#8a7b5c")
# ESPACE RECEPTION (est)
sofa(ax, 11.7, 6.3, 1.2, 0.8); sofa(ax, 12.35, 7.2, 1.2, 0.8, rot=90)
table_rect(ax, 11.85, 7.2, 0.6, 0.5)
label(ax, 12.15, 6.85, "RECEPTION", fs=4.6, c="#8a7b5c")
# salon familial
sofa(ax, 20.2, 0.6, 2.2, 0.9)
rect(ax, 21.9, 2.6, 0.9, 1.6, fc="#EFE7D8", ec="#A6957A", lw=0.7, z=7)
label(ax, 22.35, 3.4, "TV", fs=4.8, c="#8a7b5c")
table_rect(ax, 16.6, 2.6, 2.0, 0.9, chairs=0)
label(ax, 17.6, 3.4, "COIN JEUX FAMILIAL", fs=4.8, c="#8a7b5c")
sofa(ax, 13.9, 0.6, 1.9, 0.9)
# hall
counter(ax, 20.4, 5.2, 2.2, 0.55)
label(ax, 21.5, 5.75, "CONSOLE", fs=4.6, c="#8a7b5c")
counter(ax, 18.8, 7.5, 2.0, 0.5)
label(ax, 19.8, 8.05, "BANC", fs=4.6, c="#8a7b5c")
# WC visiteurs
toilet_fixture(ax, 20.9, 12.4); lavabo(ax, 21.9, 11.7, 0.6)
# salle a manger
table_rect(ax, 16.6, 14.7, 3.2, 1.3, chairs=12)
# cuisine
counter(ax, 6.0, 16.25, 3.4, 0.65)
counter(ax, 5.5, 13.9, 0.6, 2.4)
island_kitchen(ax, 6.6, 14.7, 2.6, 1.2)
rect(ax, 7.6, 16.25, 0.9, 0.65, fc="#FFFFFF", ec="#8F8F8F", lw=0.7, z=7)
label(ax, 8.05, 16.57, "FRIGO", fs=4.2, c="#8a7b5c")
rect(ax, 8.6, 16.25, 0.9, 0.65, fc="#FFFFFF", ec="#8F8F8F", lw=0.7, z=7)
label(ax, 9.05, 16.57, "FOURS", fs=4.2, c="#8a7b5c")
# salon de reception
sofa(ax, 9.8, 14.0, 1.7, 0.8); sofa(ax, 11.0, 14.6, 1.5, 0.8, rot=90)
table_rect(ax, 10.2, 15.0, 0.9, 0.6)
# pantry
counter(ax, 5.6, 9.0, 3.6, 0.6)
counter(ax, 5.6, 12.8, 3.6, 0.6)
# arriere-cuisine
counter(ax, 0.15, 11.6, 3.0, 0.6)
counter(ax, 4.7, 11.6, 0.6, 1.7)
rect(ax, 1.4, 12.4, 1.6, 0.8, fc="#FFFFFF", ec="#8F8F8F", lw=0.7, z=7)
label(ax, 2.2, 12.8, "CONGEL.", fs=4.2, c="#8a7b5c")
# buanderie
rect(ax, 0.15, 8.1, 1.0, 0.7, fc="#FFFFFF", ec="#8F8F8F", lw=0.7, z=7)
label(ax, 0.65, 8.45, "LL", fs=4.2, c="#8a7b5c")
rect(ax, 1.25, 8.1, 1.0, 0.7, fc="#FFFFFF", ec="#8F8F8F", lw=0.7, z=7)
label(ax, 1.75, 8.45, "SL", fs=4.2, c="#8a7b5c")
# local personnel
counter(ax, 0.15, 13.8, 1.2, 0.6)
# vestiaire personnel
toilet_fixture(ax, 3.1, 6.2); lavabo(ax, 4.3, 6.2, 0.6)
shower(ax, 3.3, 7.0, 0.9, 0.9)
# cellier
rect(ax, 0.3, 10.0, 1.9, 1.1, fc="#EFE9DB", ec="#A6957A", lw=0.6, z=7)
label(ax, 1.25, 10.55, "RAYONNAGES", fs=4.2, c="#8a7b5c")
# stock
rect(ax, 3.0, 14.0, 2.0, 2.8, fc="#EFE9DB", ec="#A6957A", lw=0.6, z=7)
label(ax, 4.0, 15.4, "RAYONNAGES", fs=4.2, c="#8a7b5c")

# =========================== GARAGE (batiment annexe 16 x 15,2 m) ===========================
GY = -23.0
rect(ax, 0, GY - 15.2, 16, 15.2, fc="#F4EFE6", ec="#55524E", lw=2.2, z=1)
# murs perimetriques
W(ax, 0, GY, 16, GY)                                  # nord (vers villa)
W(ax, 0, GY, 0, GY - 15.2)                            # ouest
W(ax, 0, GY - 15.2, 16, GY - 15.2)                    # sud
W(ax, 16, GY - 15.2, 16, GY - 11.4); W(ax, 16, GY - 10.6, 16, GY - 8.6)   # est (portes)
W(ax, 16, GY - 7.8, 16, GY - 3.0); W(ax, 16, GY - 2.2, 16, GY)
# portes sectionnelles (face est)
for yy, lab in ((GY - 11.4, "PORTE SECTIONNELLE AUTO 5,2 m"), (GY - 3.0, "PORTE SECTIONNELLE AUTO 5,2 m")):
    ax.add_line(plt.Line2D([16, 16], [yy, yy + 2.0], lw=1.2, color="#7A7A7A", zorder=5))
    for k in np.arange(16.15, 16.95, 0.22):
        ax.plot([k, k], [yy, yy + 2.0], color="#7A7A7A", lw=0.5, zorder=5)
    label(ax, 17.2, yy + 1.0, lab, fs=4.6, c="#444444", bold=True, rot=90)
# places de stationnement (4 colonnes x 2 rangees)
for cx in (0.7, 3.7, 6.7, 9.7):
    parking_spot(ax, cx, GY - 14.4, 2.6, 4.8)
    parking_spot(ax, cx, GY - 7.4, 2.6, 4.8)
label(ax, 14.1, GY - 10.2, "AIRE DE\nMANOEUVRE", fs=5.0, c="#666666", rot=90)
# atelier + lavage (bande nord)
rect(ax, 0.9, GY - 2.6, 6.4, 2.4, fc="#EFE6D2", ec="#9A8F7C", lw=0.9, z=3)
label(ax, 4.1, GY - 1.4, "ATELIER MECANIQUE + OUTILLAGE", fs=5.0, c="#5b5b5b", bold=True)
rect(ax, 7.7, GY - 2.6, 4.4, 2.4, fc="#D8E9F5", ec="#5FA8CE", lw=0.9, z=3)
label(ax, 9.9, GY - 1.4, "ESPACE LAVAGE", fs=5.0, c="#2f6d92", bold=True)
# bornes EV
for cx in (2.0, 5.0, 8.0, 11.0):
    ax.add_patch(plt.Circle((cx, GY - 14.0), 0.18, fc="#3E8E5A", ec="none", zorder=6))
    ax.add_patch(plt.Circle((cx, GY - 7.0), 0.18, fc="#3E8E5A", ec="none", zorder=6))
label(ax, 6.5, GY - 13.4, "BORNES EV 22 kW", fs=4.2, c="#2f6d46")
label(ax, 6.5, GY - 6.4, "BORNES EV 22 kW", fs=4.2, c="#2f6d46")
# vitrine showroom (facade ouest)
glass(ax, 0, GY - 10.4, 0, GY - 12.6)
label(ax, -1.1, GY - 11.5, "VITRINE\nSHOWROOM", fs=4.6, c="#4b718c", rot=90)
# liaison couverte villa <-> garage (le long du jardin ouest)
ax.add_line(plt.Line2D([0.6, 0.6], [GY, 5.2], lw=2.6, color="#C9C3B8", zorder=2))
ax.add_line(plt.Line2D([0.6, 0.6], [GY, 5.2], lw=0.8, color="#8F8980", ls=(0, (6, 3)), zorder=2))
label(ax, -0.5, (GY + 5.2) / 2, "LIAISON COUVERTE ~28 m", fs=5.0, c="#555555", rot=90)
label(ax, 8.0, GY + 1.3, "GARAGE PRIVE - 8 PLACES CONFORTABLES", fs=6.8, c="#222222", bold=True)
label(ax, 8.0, GY + 0.4, "ventilation mecanique - eclairage LED 500 lux - videosurveillance", fs=5.0, c="#666666")
label(ax, 8.0, GY - 16.6, "16,0 m", fs=6.0, c="#8A8A8A")
label(ax, 16.8, GY - 7.6, "15,2 m", fs=6.0, c="#8A8A8A", rot=90)

# =========================== COTES + HABILLAGE ===========================
dim(ax, 0, -39.8, 23, -39.8, "23,00 m", off=-2.2, c="#4A4A4A", fs=6.8)
dim(ax, 25.2, 0, 25.2, 17, "17,00 m", off=2.0, c="#4A4A4A", fs=6.8)
north(ax, 24.6, 2.2)

title_block(ax, 15.6, 17.3, 9.4, 3.3, "PLAN DU REZ-DE-CHAUSSEE",
            "ECH. 1/100", "Emprise villa 391 m2 | Garage 211 m2 | Piscine 58 m2")

# annotations fonctionnelles
label(ax, 2.7, -4.0, "ACCES DE SERVICE\n(porte separee ouest)", fs=5.2, c="#555555")
ax.add_patch(plt.Circle((0.45, -0.9), 0.3, fc="none", ec="#B07A3B", lw=1.0, zorder=8))
ax.annotate("", xy=(0.45, -1.2), xytext=(2.3, -3.6),
            arrowprops=dict(arrowstyle="-|>", color="#B07A3B", lw=0.9))
label(ax, 20.6, -0.9, "ENTREE PRINCIPALE", fs=5.6, c="#8a5a1f", bold=True)
ax.annotate("", xy=(23, 6.6), xytext=(21.2, -0.7),
            arrowprops=dict(arrowstyle="-|>", color="#8a5a1f", lw=0.9))

plt.tight_layout(pad=0.4)
plt.savefig(os.path.join(_BASE, "02_plan_rdc.png"), facecolor="#FFFFFF", bbox_inches="tight")
print("OK plan RDC")
