# -*- coding: utf-8 -*-
"""
VILLA HORIZON - Estimation budgetaire detaillee (Bénin, 2026)
Genere : 07_budget_estimation.xlsx (multi-feuilles) + graphique de repartition
3 scenarios : A = haut standing renforce | B = luxe cible | C = ultra-luxe
"""
import os
_BASE = os.path.dirname(os.path.abspath(__file__))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.drawing.image import Image as XlImage

EUR = 655.957          # taux fixe FCFA/EUR
MIO = 1_000_000

# ---------------------------------------------------------------- styles
DARK   = "1B1F26"; GOLD = "C9A25C"; GOLD_L = "F3E7CC"; GREY = "F5F3EC"
WHITE  = "FFFFFF"; SOFT = "EDEAE2"
f_title  = Font(name="Georgia", size=15, bold=True, color="1B1F26")
f_sub    = Font(size=10, italic=True, color="666666")
f_head   = Font(size=10, bold=True, color="FFFFFF")
f_bold   = Font(size=10, bold=True, color="1B1F26")
f_txt    = Font(size=10, color="222222")
f_small  = Font(size=9, color="555555")
f_total  = Font(size=11, bold=True, color="1B1F26")
fill_head   = PatternFill("solid", fgColor=DARK)
fill_gold   = PatternFill("solid", fgColor=GOLD)
fill_band   = PatternFill("solid", fgColor=GREY)
fill_total  = PatternFill("solid", fgColor=GOLD_L)
thin = Side(style="thin", color="BBBBBB")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

def style_header(ws, row, ncols, height=22):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=row, column=c)
        cell.font = f_head; cell.fill = fill_head; cell.border = border
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[row].height = height

def put(ws, r, c, v, font=f_txt, fill=None, align=None, num=None, border_=border):
    cell = ws.cell(row=r, column=c, value=v)
    cell.font = font; cell.border = border_
    if fill: cell.fill = fill
    if align: cell.alignment = align
    if num: cell.number_format = num
    return cell

def band(ws, r, ncols, banded):
    if banded:
        for c in range(1, ncols + 1):
            ws.cell(row=r, column=c).fill = fill_band

# ---------------------------------------------------------------- lots
# (designation, unite, quantite, PU A, PU B, PU C)  — forfait si qte vide
LOTS = [
    ("Villa R+2 cle en main (pierre, bois, beton architectonique, mur-rideau RDC, marbre, menuiseries aluminium)", "m2", 1040, 550_000, 750_000, 950_000),
    ("Garage prive 8 places + atelier + lavage + vitrine showroom", "m2", 243, 350_000, 450_000, 550_000),
    ("Piscine a debordement + jacuzzi + LED immergees + filtration", "forfait", 1, 18, 22, 28),
    ("Pool house, bar exterieur, cuisine exterieure, pergolas bois-metal", "forfait", 1, 8, 10, 12),
    ("Cloture securisee 470 ml + 3 portails automatiques + poste de garde", "forfait", 1, 20, 26, 32),
    ("Voirie interne (allee, cour, service, route elevage) + eclairage exterieur", "forfait", 1, 14, 18, 22),
    ("Amenagement paysager 13 000 m2 + irrigation automatique + eclairage jardin", "forfait", 1, 20, 26, 32),
    ("Energie : centrale PV 16 kWc + batteries + groupe electrogene + basculement auto", "forfait", 1, 38, 45, 55),
    ("Eau : forage + reserve + traitement + recuperation pluviale + gestion intelligente", "forfait", 1, 12, 15, 18),
    ("Smart home : domotique, reseau file, Wi-Fi maille, securite, controle d'acces", "forfait", 1, 28, 35, 42),
    ("Batiments d'elevage (production, reproduction, maternite, jeunes, engraissement, stockage, sanitaire, admin, quai)", "m2", 500, 300_000, 350_000, 450_000),
    ("Automatisation elevage (alimentation, eau, ventilation, climat, alertes) + logiciel de gestion", "forfait", 1, 22, 28, 35),
    ("Equipements elevage : cages, silos, reserve d'eau, local technique, materiel", "forfait", 1, 18, 23, 28),
    ("Mobilier et decoration de la villa (salons, chambres, suite, cinema)", "forfait", 1, 70, 90, 120),
    ("Equipements : cuisine professionnelle, home cinema, salle de sport, electromenager", "forfait", 1, 35, 45, 60),
    ("Equipements garage : bornes EV, ventilation, outillage atelier", "forfait", 1, 12, 15, 18),
    ("Etudes prealables, permis, levés, sondages geotechniques", "forfait", 1, 4, 5, 6),
]

def lot_amount(lot, k):
    """k = 0/1/2 -> A/B/C ; PU en FCFA ou millions FCFA selon l'unite"""
    qte = lot[2]
    pu = lot[3 + k]
    if lot[1] == "m2":
        return qte * pu
    return pu * MIO

def compute(k, honor_pct=0.10, aleas_pct=0.12):
    st = sum(lot_amount(l, k) for l in LOTS)
    hon = st * honor_pct
    ale = (st + hon) * aleas_pct
    return st, hon, ale, st + hon + ale

A = compute(0); B = compute(1); C = compute(2)
print("A (haut standing renforce): {:,} FCFA = {:.2f} MEUR".format(int(A[3]), A[3] / EUR / 1e6))
print("B (luxe cible)            : {:,} FCFA = {:.2f} MEUR".format(int(B[3]), B[3] / EUR / 1e6))
print("C (ultra-luxe)            : {:,} FCFA = {:.2f} MEUR".format(int(C[3]), C[3] / EUR / 1e6))

# ---------------------------------------------------------------- graphique
names = [l[0][:46] + ("…" if len(l[0]) > 46 else "") for l in LOTS]
vals = [lot_amount(l, 1) / MIO for l in LOTS]
order = np.argsort(vals)
fig, ax = plt.subplots(figsize=(9.5, 6.2), dpi=140)
colors = ["#8a5a1f" if ("levage" in names[i] or "Villa" in names[i]) else
          ("#3E5F8A" if ("nergie" in names[i] or "Eau" in names[i] or "Smart" in names[i]) else
           ("#7FA95F" if ("aysag" in names[i] or "Cloture" in names[i] or "Voirie" in names[i]) else "#C9A25C"))
          for i in order]
ax.barh([names[i] for i in order], [vals[i] for i in order], color=colors, height=0.62)
for i in order:
    ax.text(vals[i] + 4, order.tolist().index(i), f"{vals[i]:,.0f} M", va="center",
            fontsize=7.5, color="#333333")
ax.set_xlabel("Millions FCFA (scenario B - luxe cible)", fontsize=9)
ax.set_title("Répartition du budget par lot — VILLA HORIZON", fontsize=12,
             fontweight="bold", color="#1B1F26", loc="left")
ax.spines[["top", "right"]].set_visible(False)
ax.tick_params(labelsize=8)
plt.tight_layout()
CHART = os.path.join(_BASE, "budget_repartition.png")
plt.savefig(CHART, facecolor="white", bbox_inches="tight")
plt.close()
print("graphique OK")

# ---------------------------------------------------------------- classeur
wb = Workbook()

# ================= FEUILLE 0 : SYNTHESE =================
ws = wb.active; ws.title = "00 SYNTHESE"
ws.sheet_view.showGridLines = False
for c, w in zip("ABCDEFG", (46, 20, 20, 20, 20, 20, 20)):
    ws.column_dimensions[c].width = w
ws.merge_cells("A1:G1"); put(ws, 1, 1, "VILLA HORIZON — ESTIMATION BUDGÉTAIRE", font=f_title)
ws.merge_cells("A2:G2"); put(ws, 2, 1, "Domaine privé contemporain ultra-luxueux · Abomey-Calavi, Bénin · Base prix 2026 · 1 € = 655,957 FCFA", font=f_sub)
ws.merge_cells("A3:G3"); put(ws, 3, 1, "Estimation conceptuelle — à affiner par un économiste de la construction et des appels d'offres locaux avant tout engagement.", font=Font(size=9, bold=True, color="8A5A1F"))
ws.row_dimensions[1].height = 24; ws.row_dimensions[2].height = 16

r = 5
put(ws, r, 1, "SYNTHÈSE DES 3 SCÉNARIOS", font=f_head, fill=fill_head); ws.merge_cells(f"A{r}:G{r}")
r += 1
heads = ["Poste", "Scénario A — Haut standing renforcé", "Scénario B — Luxe cible (recommandé)", "Scénario C — Ultra-luxe", "", "", ""]
style_header(ws, r, 7)
for c, h in enumerate(heads[:4], start=1):
    ws.cell(row=r, column=c, value=h)
ws.merge_cells(f"B{r}:C{r}"); ws.merge_cells(f"D{r}:E{r}"); ws.merge_cells(f"F{r}:G{r}")
ws.cell(row=r, column=2, value=heads[1]); ws.cell(row=r, column=4, value=heads[2]); ws.cell(row=r, column=6, value=heads[3])
r += 1

def scenario_row(ws, r, label, a, b, c, bold=False, fill_=None):
    put(ws, r, 1, label, font=f_bold if bold else f_txt, fill=fill_)
    for col, v in ((2, a), (4, b), (6, c)):
        put(ws, r, col, v, font=f_bold if bold else f_txt, fill=fill_,
            align=Alignment(horizontal="right"))
        put(ws, r, col + 1, "", fill=fill_)
    band(ws, r, 7, r % 2 == 0)

scenario_row(ws, r, "Sous-total travaux (16 lots + études)", *[f"{x[0]:,.0f} FCFA" for x in (A, B, C)])
r += 1
scenario_row(ws, r, "Honoraires (architecte, ingénierie, contrôle) — 10 %", *[f"{x[1]:,.0f} FCFA" for x in (A, B, C)])
r += 1
scenario_row(ws, r, "Aléas & imprévus — 12 %", *[f"{x[2]:,.0f} FCFA" for x in (A, B, C)])
r += 1
put(ws, r, 1, "TOTAL INVESTISSEMENT (hors terrain)", font=f_total, fill=fill_total)
for col, x in ((2, A), (4, B), (6, C)):
    put(ws, r, col, f"{x[3]:,.0f} FCFA", font=f_total, fill=fill_total, align=Alignment(horizontal="right"))
    put(ws, r, col + 1, "", fill=fill_total)
band(ws, r, 7, True)
r += 1
put(ws, r, 1, "Équivalent en euros", font=f_total, fill=fill_gold)
for col, x in ((2, A), (4, B), (6, C)):
    put(ws, r, col, f"{x[3] / EUR / 1e6:,.2f} M€", font=f_total, fill=fill_gold, align=Alignment(horizontal="right"))
    put(ws, r, col + 1, "", fill=fill_gold)
r += 2

notes = [
    "• Scénario A : finitions haut standing locales, marbres sélectionnés, vitrage RDC simple, équipements milieu de gamme.",
    "• Scénario B (recommandé) : pierre naturelle, mur-rideau, domotique complète, mobilier designer, équipements haut de gamme importés.",
    "• Scénario C : ultra-luxe — marbres rares, menuiseries premium, œuvres d'art, salle de sport professionnelle, cinéma 7.2.4.",
    "• Le terrain n'est pas inclus (valeur dépend de la localisation : 15 000 à 60 000 FCFA/m² à Abomey-Calavi selon le quartier).",
    "• Prévoir 1,5 % du coût des travaux par an pour l'entretien courant (voir feuille EXPLOITATION).",
]
for n in notes:
    ws.merge_cells(f"A{r}:G{r}"); put(ws, r, 1, n, font=f_small); ws.row_dimensions[r].height = 15; r += 1
r += 1
img = XlImage(CHART)
img.width = 760
img.height = 500
ws.add_image(img, f"A{r}")

# ================= FEUILLE 1 : DETAIL DES LOTS =================
ws1 = wb.create_sheet("01 DETAIL LOTS (B)")
ws1.sheet_view.showGridLines = False
widths = (62, 11, 12, 16, 16, 16)
for c, w in zip("ABCDEF", widths):
    ws1.column_dimensions[c].width = w
ws1.merge_cells("A1:F1"); put(ws1, 1, 1, "DÉTAIL DES LOTS — SCÉNARIO B (LUXE CIBLE)", font=f_title)
ws1.merge_cells("A2:F2"); put(ws1, 2, 1, "Prix unitaires indicatifs Bénin 2026 — montants en FCFA", font=f_sub)
r = 4
for c, h in enumerate(["Désignation", "Unité", "Quantité", "PU (FCFA)", "Montant (FCFA)", "Montant (€)"], start=1):
    put(ws1, r, c, h, font=f_head, fill=fill_head, align=Alignment(horizontal="center", wrap_text=True))
ws1.row_dimensions[r].height = 24
r += 1
tot = 0
for l in LOTS:
    amt = lot_amount(l, 1); tot += amt
    pu = l[4] if l[1] == "m2" else f"{l[4]:,.0f} M"
    put(ws1, r, 1, l[0], font=f_txt)
    put(ws1, r, 2, l[1], align=Alignment(horizontal="center"))
    put(ws1, r, 3, l[2] if l[2] else "—", align=Alignment(horizontal="center"), num="#,##0")
    put(ws1, r, 4, pu, align=Alignment(horizontal="right"), num="#,##0")
    put(ws1, r, 5, amt, align=Alignment(horizontal="right"), num="#,##0")
    put(ws1, r, 6, amt / EUR, align=Alignment(horizontal="right"), num="#,##0")
    band(ws1, r, 6, r % 2 == 0)
    r += 1
put(ws1, r, 1, "SOUS-TOTAL TRAVAUX", font=f_bold, fill=fill_total)
put(ws1, r, 5, tot, font=f_bold, fill=fill_total, align=Alignment(horizontal="right"), num="#,##0")
put(ws1, r, 6, tot / EUR, font=f_bold, fill=fill_total, align=Alignment(horizontal="right"), num="#,##0")
r += 1
put(ws1, r, 1, "Honoraires (10 %)", font=f_txt); put(ws1, r, 5, B[1], align=Alignment(horizontal="right"), num="#,##0")
put(ws1, r, 6, B[1] / EUR, align=Alignment(horizontal="right"), num="#,##0"); band(ws1, r, 6, True)
r += 1
put(ws1, r, 1, "Aléas & imprévus (12 %)", font=f_txt); put(ws1, r, 5, B[2], align=Alignment(horizontal="right"), num="#,##0")
put(ws1, r, 6, B[2] / EUR, align=Alignment(horizontal="right"), num="#,##0")
r += 1
put(ws1, r, 1, "TOTAL INVESTISSEMENT (hors terrain)", font=f_total, fill=fill_gold)
put(ws1, r, 5, B[3], font=f_total, fill=fill_gold, align=Alignment(horizontal="right"), num="#,##0")
put(ws1, r, 6, B[3] / EUR, font=f_total, fill=fill_gold, align=Alignment(horizontal="right"), num="#,##0.0")
r += 2
ws1.merge_cells(f"A{r}:F{r+1}")
put(ws1, r, 1, "Ratios de contrôle : Villa = {:.0f} FCFA/m² · Garage = {:.0f} FCFA/m² · Élevage = {:.0f} FCFA/m² · "
               "Ensemble du projet = {:.0f} FCFA/m² bâti".format(750_000, 450_000, 350_000, B[0] / (1040 + 243 + 500)),
    font=f_small)
ws1.freeze_panes = "A5"

# ================= FEUILLE 2 : HYPOTHESES =================
ws2 = wb.create_sheet("02 HYPOTHESES")
ws2.sheet_view.showGridLines = False
for c, w in zip("ABCDEF", (58, 15, 16, 16, 16, 22)):
    ws2.column_dimensions[c].width = w
ws2.merge_cells("A1:F1"); put(ws2, 1, 1, "HYPOTHÈSES & PRIX UNITAIRES", font=f_title)
ws2.merge_cells("A2:F2"); put(ws2, 2, 1, "Base 2026 — à valider par devis locaux", font=f_sub)
r = 4
for c, h in enumerate(["Désignation", "Unité", "Qté", "PU Sc. A", "PU Sc. B", "PU Sc. C"], start=1):
    put(ws2, r, c, h, font=f_head, fill=fill_head, align=Alignment(horizontal="center", wrap_text=True))
ws2.row_dimensions[r].height = 22
r += 1
for l in LOTS:
    put(ws2, r, 1, l[0], font=f_txt)
    put(ws2, r, 2, l[1], align=Alignment(horizontal="center"))
    put(ws2, r, 3, l[2] if l[2] else "—", align=Alignment(horizontal="center"), num="#,##0")
    for k, c in enumerate((4, 5, 6)):
        pu = l[3 + k]
        v = f"{pu:,.0f}" if l[1] == "m2" else f"{pu:,.0f} M"
        put(ws2, r, c, v, align=Alignment(horizontal="right"))
    band(ws2, r, 6, r % 2 == 0)
    r += 1
r += 1
put(ws2, r, 1, "REPÈRES DE MARCHÉ (BÉNIN, 2025-2026)", font=f_bold, fill=fill_head)
ws2.merge_cells(f"A{r}:F{r}")
r += 1
bench = [
    "Gros œuvre seul, Cotonou / Abomey-Calavi : 100 000 – 130 000 FCFA/m²",
    "Standard clé en main : 160 000 – 220 000 FCFA/m²",
    "Haut standing local : 250 000 – 350 000 FCFA/m² (finition tôle alu, carrelage, clim)",
    "Ultra-luxe avec matériaux importés (mur-rideau, pierre, marbre, domotique) : 600 000 – 950 000 FCFA/m²",
    "Villas de standing à la vente à Cotonou (quartiers Haie Vive, Fidjrossè) : à partir de 60 – 300 M FCFA",
    "Honoraires d'architecte au Bénin : 5 à 10 % du coût des travaux",
    "Taux de change : 1 € = 655,957 FCFA (parité fixe)",
]
for b_ in bench:
    ws2.merge_cells(f"A{r}:F{r}"); put(ws2, r, 1, "• " + b_, font=f_small); ws2.row_dimensions[r].height = 14
    r += 1

# ================= FEUILLE 3 : EXPLOITATION =================
ws3 = wb.create_sheet("03 EXPLOITATION ANNUELLE")
ws3.sheet_view.showGridLines = False
for c, w in zip("ABC", (58, 18, 14)):
    ws3.column_dimensions[c].width = w
ws3.merge_cells("A1:C1"); put(ws3, 1, 1, "COÛTS D'EXPLOITATION ANNUELS ESTIMÉS (SCÉNARIO B)", font=f_title)
ws3.merge_cells("A2:C2"); put(ws3, 2, 1, "Domaine occupé en permanence — montants en FCFA / an", font=f_sub)
r = 4
for c, h in enumerate(["Poste", "Montant / an (FCFA)", "Montant / an (€)"], start=1):
    put(ws3, r, c, h, font=f_head, fill=fill_head, align=Alignment(horizontal="center"))
ws3.row_dimensions[r].height = 20
r += 1
opex = [
    ("Personnel résidence (3 gardiens, 2 jardiniers, gouvernante, 2 femmes de ménage, chauffeur, technicien)", 14_500_000),
    ("Personnel élevage (éleveur + 2 aides)", 3_600_000),
    ("Énergie : appoint réseau + carburant groupe électrogène", 7_000_000),
    ("Entretien piscine, jardins et équipements extérieurs", 4_000_000),
    ("Maintenance domotique, sécurité, climatisation", 3_500_000),
    ("Assurances (habitation, responsabilité, véhicules)", 6_000_000),
    ("Alimentation des lapins & intrants d'élevage", 8_000_000),
    ("Consommables & divers", 3_500_000),
]
tot_o = sum(v for _, v in opex)
for name, v in opex:
    put(ws3, r, 1, name, font=f_txt)
    put(ws3, r, 2, v, align=Alignment(horizontal="right"), num="#,##0")
    put(ws3, r, 3, v / EUR, align=Alignment(horizontal="right"), num="#,##0")
    band(ws3, r, 3, r % 2 == 0)
    r += 1
put(ws3, r, 1, "TOTAL CHARGES ANNUELLES", font=f_total, fill=fill_total)
put(ws3, r, 2, tot_o, font=f_total, fill=fill_total, align=Alignment(horizontal="right"), num="#,##0")
put(ws3, r, 3, tot_o / EUR, font=f_total, fill=fill_total, align=Alignment(horizontal="right"), num="#,##0")
r += 2
put(ws3, r, 1, "POTENTIEL DE RECETTES DE L'ÉLEVAGE", font=f_bold, fill=fill_head)
ws3.merge_cells(f"A{r}:C{r}")
r += 1
rev_notes = [
    "• Cheptel indicatif : 600 à 800 femelles reproductrices sur 500 m² bâtis (cuniculture intensive moderne).",
    "• Production potentielle : 30 000 à 40 000 lapereaux / an (rythme 6-7 portées/an, 8-10 lapereaux/portée).",
    "• Prix de vente indicatif Bénin : 3 500 – 5 000 FCFA / lapin vif (poids 2 – 2,5 kg).",
    "• Recettes brutes potentielles : 120 à 180 M FCFA/an ; marge nette réaliste 15 à 25 % après charges.",
    "• L'élevage peut donc couvrir une large part, voire la totalité, des charges annuelles du domaine.",
]
for n in rev_notes:
    ws3.merge_cells(f"A{r}:C{r}"); put(ws3, r, 1, n, font=f_small); ws3.row_dimensions[r].height = 14
    r += 1

# ================= FEUILLE 4 : RECOMMANDATIONS =================
ws4 = wb.create_sheet("04 RECOMMANDATIONS")
ws4.sheet_view.showGridLines = False
ws4.column_dimensions["A"].width = 110
ws4.merge_cells("A1:A1"); put(ws4, 1, 1, "RECOMMANDATIONS DE MAÎTRISE DU BUDGET", font=f_title)
r = 3
recs = [
    ("PHASAGE RECOMMANDÉ (24 – 30 mois au total)", [
        "Phase 0 — Études & autorisations (3 à 6 mois) : architecte, plans d'exécution, permis (TeleDAC), études de sol.",
        "Phase 1 — Gros œuvre & clos couvert (14 à 20 mois) : VRD, villa R+2, garage, piscine, clôture, énergie.",
        "Phase 2 — Finitions & domotique (4 à 6 mois) : revêtements, équipements, mobilier, aménagements paysagers.",
        "Phase 3 — Élevage (5 à 7 mois, peut démarrer en parallèle de la phase 2) : bâtiments, automatisation, cheptel.",
    ]),
    ("CONTRATS & CONTRÔLE", [
        "Choisir des entreprises par appel d'offres (3 devis minimum par lot) avec bordereaux détaillés.",
        "Contrat à prix ferme et non révisable, pénalités de retard, retenue de garantie de 5 %.",
        "Faire contrôler le chantier par un bureau de contrôle indépendant (mission complète).",
        "Acheter les matériaux sensibles (marbre, menuiseries, équipements) en direct avec l'architecte.",
    ]),
    ("ÉCONOMIES POSSIBLES SANS PERTE DE QUALITÉ", [
        "Vitrage uniquement au RDC (déjà prévu) : économie notable sur les étages en murs pleins.",
        "Équipements de salle de sport et home cinéma en 2e tranche (après emménagement).",
        "Mobilier importé progressivement ; prévoir 30 % du budget mobilier en local (artisanat d'art).",
        "Démarrer l'élevage avec 200 femelles puis extension interne (l'automatisation est dimensionnée d'emblée).",
    ]),
    ("RISQUES À ANTICIPER", [
        "Inflation des matériaux importés (ciment, acier, aluminium) : sécuriser les prix par des approvisionnements anticipés.",
        "Taux de change pour les importations en devise : privilégier les fournisseurs facturant en FCFA.",
        "Main-d'œuvre spécialisée rare pour mur-rideau, piscine à débordement et domotique : contractualiser tôt.",
        "Saison des pluies (avril-juillet, septembre-octobre) : caler le gros œuvre sur la saison sèche.",
    ]),
]
for title, items in recs:
    put(ws4, r, 1, title, font=f_bold, fill=fill_gold)
    ws4.merge_cells(f"A{r}:A{r}")
    r += 1
    for it in items:
        ws4.merge_cells(f"A{r}:A{r}")
        put(ws4, r, 1, "• " + it, font=f_txt)
        ws4.row_dimensions[r].height = 28
        r += 1
    r += 1
ws4.merge_cells(f"A{r}:A{r}")
put(ws4, r, 1, "⚠ Rappel : estimation conceptuelle indicative (base prix 2026). Les montants définitifs "
               "dépendront des études d'exécution, du choix des entreprises et des matériaux. "
               "Faire valider par un économiste de la construction local (métré + DPGF).",
    font=Font(size=9.5, bold=True, color="8A5A1F"))
ws4.row_dimensions[r].height = 40

OUT = os.path.join(_BASE, "07_budget_estimation.xlsx")
wb.save(OUT)
print("OK", OUT, round(os.path.getsize(OUT) / 1e6, 2), "Mo")
