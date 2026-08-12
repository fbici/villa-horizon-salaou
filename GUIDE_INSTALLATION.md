# 🚀 GUIDE — Exécuter le projet sur votre ordinateur

Ce guide explique comment télécharger et exécuter les scripts Python du projet
**VILLA HORIZON** en local, pour générer (ou régénérer) les plans, la maquette 3D
et la présentation HTML.

---

## 0. Deux façons de voir le rendu

| Objectif | Méthode |
|---|---|
| **Juste regarder le dossier** | Ouvrir `presentation.html` dans un navigateur (Chrome, Firefox, Edge…). **Aucun Python nécessaire** : toutes les images y sont déjà embarquées. |
| **Régénérer / modifier les plans** | Exécuter les scripts Python (instructions ci-dessous). |

> Les 10 rendus photoréalistes (`render_01` … `render_10`) sont des images générées
> par IA et déjà fournies dans le dossier. Les scripts Python génèrent uniquement
> les **planches techniques** (plans 2D, élévation, coupe, toiture, maquette 3D
> isométrique) et la présentation HTML.

---

## 1. Installer Python (une seule fois)

- **Windows** : télécharger Python sur https://www.python.org/downloads/ (cocher
  ✅ « Add Python to PATH » pendant l'installation).
- **macOS** : Python est souvent déjà présent (`python3 --version`), sinon
  `brew install python` ou le site officiel.
- **Linux** : `sudo apt install python3 python3-pip` (Debian/Ubuntu).

Vérifier dans un terminal (PowerShell, Terminal, cmd…) :

```bash
python --version
# ou sur macOS/Linux :
python3 --version
```

→ doit afficher **Python 3.8 ou plus récent** (3.9+ recommandé).

---

## 2. Installer les dépendances (une seule fois)

Ouvrir un terminal **dans le dossier du projet** (`domaine/`), puis :

```bash
pip install -r requirements.txt
```

(Si `pip` est introuvable : `python -m pip install -r requirements.txt`.)

Cela installe :
- `matplotlib` → dessin des plans
- `numpy` → calculs géométriques
- `Pillow` → traitement d'images (présentation HTML)

**Astuce (recommandé)** : utiliser un environnement virtuel pour ne rien
mélanger avec vos autres projets :

```bash
python -m venv .venv
# Windows :
.venv\Scripts\activate
# macOS / Linux :
source .venv/bin/activate
pip install -r requirements.txt
```

---

## 3. Lancer la génération

Ouvrir un terminal (PowerShell sur Windows) et se placer dans le dossier `domaine/` :

```bash
cd C:\Users\HP\Downloads\Villa_Horizon_dossier\domaine
```

```bash
# Générer TOUT (6 planches + 3D + presentation.html) :
python lancer_tout.py

# Ou uniquement les 6 planches techniques :
python lancer_tout.py plans
```

Chaque étape affiche `[OK]` avec la taille du fichier produit.

### Ou script par script

```bash
python plan_domaine.py        # 01 - plan masse
python plan_rdc.py            # 02 - rez-de-chaussée
python plan_etage1.py         # 03 - 1er étage
python plan_etage2.py         # 04 - 2e étage
python planche05.py           # 05 - élévation + coupe + toiture
python vue3d.py               # 06 - maquette 3D isométrique
python build_presentation.py  # régénère presentation.html
```

---

## 4. Voir le résultat

- Ouvrir **`presentation.html`** dans le navigateur → dossier complet avec
  navigation, zoom plein écran (cliquer sur une image ; flèches ← → ; Échap).
- Ou ouvrir directement les images `01_` à `06_` (fichiers PNG haute résolution)
  avec n'importe quelle visionneuse.

---

## 5. En cas de problème

| Symptôme | Solution |
|---|---|
| `python` n'est pas reconnu (Windows) | Réinstaller Python en cochant « Add Python to PATH », ou utiliser `py` au lieu de `python` |
| `ModuleNotFoundError: matplotlib` | Lancer `pip install -r requirements.txt` dans le bon dossier |
| Erreurs de police / caractères | Les scripts utilisent la police DejaVu, livrée avec matplotlib — mettre à jour : `pip install -U matplotlib` |
| La présentation n'a pas changé | Bien relancer `python build_presentation.py` après toute modification d'image |
| Erreur à l'import de `plan_utils` | Les scripts peuvent être lancés depuis n'importe quel dossier : ils utilisent automatiquement leur propre emplacement (chemins relatifs intégrés) |
| `FileNotFoundError` au moment d'enregistrer les PNG | Ne pas déplacer les scripts hors de leur dossier ; s'assurer d'avoir les droits d'écriture dans le dossier `domaine/` |

---

## 6. Structure des fichiers

```
domaine/
├── lancer_tout.py            ← script principal (exécute tout)
├── requirements.txt          ← dépendances
├── plan_utils.py             ← bibliothèque de dessin partagée
├── plan_domaine.py           ← plan masse
├── plan_rdc.py               ← rez-de-chaussée
├── plan_etage1.py            ← 1er étage
├── plan_etage2.py            ← 2e étage
├── planche05.py              ← élévation / coupe / toiture
├── vue3d.py                  ← maquette 3D isométrique
├── build_presentation.py     ← génère presentation.html
├── 01_…06_*.png              ← planches techniques (sorties)
├── render_01…10.png          ← rendus IA (fournis)
├── presentation.html         ← dossier interactif final
└── README_DOSSIER.md         ← sommaire du projet
```

Bonne exploration ! 🏛️
