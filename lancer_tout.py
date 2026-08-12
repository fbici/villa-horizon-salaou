# -*- coding: utf-8 -*-
"""
VILLA HORIZON - Script principal
Execute toutes les planches du dossier dans l'ordre, puis regenere
la presentation HTML autonome.

Usage :
    python lancer_tout.py            -> genere tout (plans + 3D + presentation)
    python lancer_tout.py plans      -> uniquement les 6 planches techniques
"""
import os
import subprocess
import sys
import time

DOSSIER = os.path.dirname(os.path.abspath(__file__))

ETAPES = [
    ("Plan masse du domaine",            "plan_domaine.py",  "01_plan_masse_domaine.png"),
    ("Plan du rez-de-chaussee",          "plan_rdc.py",      "02_plan_rdc.png"),
    ("Plan du premier etage (R+1)",      "plan_etage1.py",   "03_plan_etage1.png"),
    ("Plan du deuxieme etage (R+2)",     "plan_etage2.py",   "04_plan_etage2.png"),
    ("Elevation + coupe + toiture",      "planche05.py",     "05_elevation_coupe_toiture.png"),
    ("Maquette 3D isometrique",          "vue3d.py",         "06_maquette_3d_domaine.png"),
    ("Estimation budgetaire (Excel)",    "budget.py",           "07_budget_estimation.xlsx"),
    ("Presentation HTML autonome",       "build_presentation.py", "presentation.html"),
]

def main():
    mode = "tout"
    if len(sys.argv) > 1 and sys.argv[1].lower() in ("plans", "plan"):
        mode = "plans"

    print("=" * 70)
    print("  VILLA HORIZON - GENERATION DU DOSSIER DE CONCEPTION")
    print("=" * 70)

    echecs = []
    t0 = time.time()
    for titre, script, sortie in ETAPES:
        if mode == "plans" and titre == "Presentation HTML autonome":
            print("\n[MODE 'plans'] Presentation HTML ignoree.")
            continue
        chemin_script = os.path.join(DOSSIER, script)
        print(f"\n>>> {titre} ...")
        if not os.path.exists(chemin_script):
            print(f"    [!] Fichier manquant : {script}")
            echecs.append(script)
            continue
        resultat = subprocess.run(
            [sys.executable, chemin_script],
            cwd=DOSSIER,
            capture_output=True,
            text=True,
        )
        if resultat.returncode == 0:
            sortie_complete = os.path.join(DOSSIER, sortie)
            if os.path.exists(sortie_complete):
                taille_mo = os.path.getsize(sortie_complete) / 1e6
                print(f"    [OK] {sortie}  ({taille_mo:.2f} Mo)")
            else:
                print(f"    [OK] termine (sortie non detectee)")
        else:
            print(f"    [ERREUR] voir trace ci-dessous :")
            print(resultat.stderr[-1200:])
            echecs.append(script)

    duree = time.time() - t0
    print("\n" + "=" * 70)
    if echecs:
        print(f"  TERMINE AVEC {len(echecs)} ERREUR(S) en {duree:.0f} s : {', '.join(echecs)}")
        print("  Verifiez que les dependances sont installees :")
        print("      pip install -r requirements.txt")
        sys.exit(1)
    print(f"  TOUT EST GENERE en {duree:.0f} s.")
    print(f"  -> Ouvrez 'presentation.html' dans votre navigateur pour voir le dossier.")
    print("=" * 70)

if __name__ == "__main__":
    main()
