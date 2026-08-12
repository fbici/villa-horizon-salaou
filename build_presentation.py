# -*- coding: utf-8 -*-
"""Génère la présentation HTML autonome du projet VILLA HORIZON (images embarquées)."""
import base64, io, os
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))  # dossier du script (portable)

def img64(path, maxw=1500, q=80):
    im = Image.open(path).convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=q)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

IM = {name: img64(os.path.join(ROOT, name)) for name in [
    "01_plan_masse_domaine.png", "02_plan_rdc.png", "03_plan_etage1.png",
    "04_plan_etage2.png", "05_elevation_coupe_toiture.png", "06_maquette_3d_domaine.png",
    "render_01_villa_piscine.png", "render_02_salon_double_hauteur.png",
    "render_03_cuisine.png", "render_04_garage_showroom.png", "render_05_elevage.png",
    "render_06_aerienne.png", "render_07_suite_parentale.png", "render_08_cinema.png",
    "render_09_entree_nuit.png", "render_10_sdb_parentale.png",
    "render_12_bureau_studio.png", "render_13_salle_a_manger.png",
    "render_14_chambre.png", "render_15_elevage_interieur.png"]}

TPL = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Villa Horizon — Domaine privé contemporain ultra-luxueux</title>
<style>
  :root{
    --bg:#0e1013; --bg2:#15181d; --card:#1b1f26; --line:#2a3038;
    --gold:#c9a25c; --gold2:#e6c98a; --txt:#e8e6e1; --mut:#9aa0a8;
  }
  *{margin:0;padding:0;box-sizing:border-box}
  html{scroll-behavior:smooth}
  body{background:var(--bg);color:var(--txt);
       font-family:'Segoe UI',system-ui,-apple-system,Roboto,Arial,sans-serif;line-height:1.65}
  ::selection{background:#c9a25c33}
  h1,h2,h3,.serif{font-family:Georgia,'Times New Roman',serif}
  .wrap{max-width:1180px;margin:0 auto;padding:0 22px}
  /* ---------- topbar ---------- */
  .topbar{position:sticky;top:0;z-index:50;background:rgba(14,16,19,.92);
          backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
  .topbar .wrap{display:flex;align-items:center;gap:26px;height:58px}
  .brand{font-family:Georgia,serif;font-size:19px;letter-spacing:2.5px;color:var(--gold2);
         white-space:nowrap}
  .brand small{display:block;font-family:'Segoe UI',sans-serif;font-size:9.5px;letter-spacing:1.2px;
               color:var(--mut);font-weight:400}
  nav{display:flex;gap:18px;flex-wrap:wrap}
  nav a{color:var(--mut);text-decoration:none;font-size:12.5px;letter-spacing:.8px;
        text-transform:uppercase;padding:6px 2px;border-bottom:2px solid transparent;transition:.2s}
  nav a:hover{color:var(--gold2);border-color:var(--gold)}
  /* ---------- hero ---------- */
  .hero{position:relative;min-height:86vh;display:flex;align-items:flex-end;
        background:#000 center/cover no-repeat}
  .hero .shade{position:absolute;inset:0;background:
        linear-gradient(180deg,rgba(10,12,14,.25) 0%,rgba(10,12,14,.15) 40%,rgba(10,12,14,.92) 100%)}
  .hero .wrap{position:relative;z-index:2;padding-bottom:64px;width:100%}
  .kicker{color:var(--gold2);letter-spacing:5px;font-size:12px;text-transform:uppercase;margin-bottom:14px}
  .hero h1{font-size:clamp(40px,7vw,86px);font-weight:500;letter-spacing:1px;line-height:1.05}
  .hero h1 em{color:var(--gold2);font-style:italic}
  .hero .sub{max-width:660px;margin-top:16px;color:#cfd2d6;font-size:16px}
  .chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}
  .chip{border:1px solid var(--gold);color:var(--gold2);border-radius:999px;
        padding:7px 16px;font-size:12.5px;letter-spacing:.6px;background:#00000040}
  .cta{display:inline-block;margin-top:30px;background:var(--gold);color:#151208;
       text-decoration:none;font-weight:600;letter-spacing:1px;font-size:13px;
       padding:14px 30px;border-radius:3px;transition:.2s}
  .cta:hover{background:var(--gold2)}
  /* ---------- sections ---------- */
  section{padding:86px 0;border-bottom:1px solid var(--line)}
  .secnum{color:var(--gold);letter-spacing:4px;font-size:12px;text-transform:uppercase}
  h2{font-size:clamp(26px,3.4vw,40px);font-weight:500;margin:10px 0 8px}
  .lead{color:var(--mut);max-width:820px;font-size:15px}
  .grid2{display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:34px}
  .grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:34px}
  .grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:30px}
  @media(max-width:900px){.grid2,.grid3,.grid4{grid-template-columns:1fr 1fr}}
  @media(max-width:600px){.grid2,.grid3,.grid4{grid-template-columns:1fr}}
  .card{background:var(--card);border:1px solid var(--line);border-radius:10px;
        padding:22px;transition:.25s}
  .card:hover{border-color:var(--gold);transform:translateY(-3px)}
  .card h3{font-family:Georgia,serif;font-weight:500;color:var(--gold2);font-size:17px;margin-bottom:8px}
  .card p,.card li{color:var(--mut);font-size:13.5px}
  .card ul{list-style:none;margin-top:6px}
  .card li{padding:3px 0 3px 18px;position:relative}
  .card li:before{content:"—";position:absolute;left:0;color:var(--gold)}
  .tag{display:inline-block;font-size:10.5px;letter-spacing:1.5px;color:var(--gold);
       text-transform:uppercase;margin-bottom:6px}
  /* ---------- figures ---------- */
  .fig{margin-top:38px;background:var(--card);border:1px solid var(--line);
       border-radius:12px;overflow:hidden}
  .fig img{width:100%;display:block;cursor:zoom-in;background:#000}
  .fig figcaption{padding:14px 20px;font-size:12.5px;color:var(--mut)}
  .fig figcaption b{color:var(--gold2);font-weight:600}
  .fig.full{margin-top:26px}
  .gallery{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:36px}
  @media(max-width:800px){.gallery{grid-template-columns:1fr 1fr}}
  @media(max-width:520px){.gallery{grid-template-columns:1fr}}
  .gitem{position:relative;border-radius:10px;overflow:hidden;border:1px solid var(--line);
         cursor:zoom-in;background:#000}
  .gitem img{width:100%;height:220px;object-fit:cover;display:block;transition:.35s;opacity:.92}
  .gitem:hover img{transform:scale(1.05);opacity:1}
  .gitem .cap{position:absolute;left:0;right:0;bottom:0;padding:26px 14px 10px;font-size:12px;
        background:linear-gradient(transparent,rgba(0,0,0,.85));color:#e8e6e1}
  /* ---------- table ---------- */
  table{width:100%;border-collapse:collapse;margin-top:30px;font-size:13.5px}
  th,td{border:1px solid var(--line);padding:10px 14px;text-align:left}
  th{background:var(--card);color:var(--gold2);font-weight:600;letter-spacing:.5px}
  td{color:var(--mut)}
  td b{color:var(--txt);font-weight:600}
  /* ---------- note ---------- */
  .note{margin-top:44px;border:1px solid var(--gold);border-radius:12px;padding:26px;
        background:linear-gradient(135deg,#1c1608,#141210)}
  .note h3{color:var(--gold2);font-family:Georgia,serif;font-weight:500;margin-bottom:10px}
  .note p{color:#cfc6b0;font-size:13.5px}
  footer{padding:44px 0 60px;color:var(--mut);font-size:12.5px}
  footer .wrap{display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px}
  /* ---------- lightbox ---------- */
  .lb{position:fixed;inset:0;background:rgba(5,6,8,.96);z-index:100;display:none;
      align-items:center;justify-content:center;flex-direction:column}
  .lb.open{display:flex}
  .lb img{max-width:92vw;max-height:82vh;border-radius:6px;box-shadow:0 20px 80px #000}
  .lb .lcap{color:var(--mut);margin-top:14px;font-size:13px;max-width:80vw;text-align:center}
  .lb button{position:absolute;background:#ffffff14;border:1px solid #ffffff2e;color:#fff;
             font-size:22px;width:46px;height:46px;border-radius:50%;cursor:pointer;transition:.2s}
  .lb button:hover{background:var(--gold);color:#111}
  .lb .close{top:26px;right:26px}
  .lb .prev{left:26px;top:50%;transform:translateY(-50%)}
  .lb .next{right:26px;top:50%;transform:translateY(-50%)}
</style>
</head>
<body>

<div class="topbar"><div class="wrap">
  <div class="brand">VILLA HORIZON<small>DOMAINE PRIVÉ CONTEMPORAIN</small></div>
  <nav>
    <a href="#apercu">Aperçu</a><a href="#domaine">Domaine</a><a href="#architecture">Architecture</a>
    <a href="#plans">Plans</a><a href="#maquette">Maquette 3D</a><a href="#renders">Renders</a>
    <a href="#technique">Technique</a><a href="#programme">Programme</a><a href="#budget">Budget</a>
  </nav>
</div></div>

<!-- ================= HERO ================= -->
<header class="hero" id="apercu" style="background-image:url('%%render_06_aerienne.png%%')">
  <div class="shade"></div>
  <div class="wrap">
    <div class="kicker">Abomey-Calavi · Bénin · Conception conceptuelle</div>
    <h1>Villa <em>Horizon</em></h1>
    <p class="sub">Un domaine résidentiel privé contemporain ultra-luxueux : villa R+2 en pierre,
    bois et verre, garage de 8 véhicules, piscine à débordement, jardin tropical paysagé,
    résidence intelligente autonome en énergie et domaine d'élevage isolé — le tout sur un
    terrain de 13 000 m², pensé pour durer.</p>
    <div class="chips">
      <span class="chip">13 000 m² de terrain</span><span class="chip">Villa R+2 · ~1 040 m²</span>
      <span class="chip">8 chambres + suite parentale</span><span class="chip">Garage 8 véhicules</span>
      <span class="chip">Piscine à débordement</span><span class="chip">Smart home complet</span>
      <span class="chip">Solaire + batteries + groupe</span><span class="chip">Élevage autonome</span>
    </div>
    <a class="cta" href="#plans">DÉCOUVRIR LES PLANS ↓</a>
  </div>
</header>

<!-- ================= APERCU ================= -->
<section id="resume">
  <div class="wrap">
    <div class="secnum">01 · Aperçu du projet</div>
    <h2>Un véritable domaine, pas une simple façade</h2>
    <p class="lead">Le parti architectural repose sur un principe simple : une implantation
    généreuse au cœur d'un terrain paysagé, des volumes contemporains élégants et intemporels,
    une organisation intérieure qui sépare strictement la vie familiale, la réception,
    le service et la technique — et des performances énergétiques, numériques et sécuritaires
    de très haut niveau.</p>
    <div class="grid3">
      <div class="card"><div class="tag">Implantation</div>
        <h3>Retrait majestueux</h3>
        <p>La villa est posée à 47 m de la voie publique, derrière une longue allée d'accès
        et une cour paysagée : l'intimité d'un domaine privé, l'accueil d'une résidence
        d'exception.</p></div>
      <div class="card"><div class="tag">Fonctionnalité</div>
        <h3>Circulations séparées</h3>
        <p>Famille, invités, personnel et véhicules disposent chacun de leurs parcours :
        entrée monumentale, accès de service indépendant, liaison couverte villa–garage,
        route propre vers l'élevage.</p></div>
      <div class="card"><div class="tag">Résilience</div>
        <h3>Énergie & eau</h3>
        <p>Centrale photovoltaïque (toiture + champ solaire), batteries de stockage,
        groupe électrogène de secours à basculement automatique, réserve d'eau et
        gestion intelligente de l'eau.</p></div>
    </div>
    <figure class="fig"><img src="%%render_01_villa_piscine.png%%" alt="Vue piscine" data-cap="Vue d'ambiance — façade sud, piscine à débordement alignée sur le salon principal">
      <figcaption><b>Vue d'ambiance</b> — la façade sud : <b>vitrage uniquement au rez-de-chaussée</b>
      (bandeau continu sur la piscine), étages en volumes pleins pierre/bois avec fenêtres,
      pergola bois-métal, jacuzzi et pool house.</figcaption></figure>
  </div>
</section>

<!-- ================= DOMAINE ================= -->
<section id="domaine">
  <div class="wrap">
    <div class="secnum">02 · Implantation du domaine</div>
    <h2>Le plan masse : un écrin paysager de 1,3 hectare</h2>
    <p class="lead">Terrain de 130 × 100 m entièrement clos. La villa (23 × 17 m) est implantée
    au cœur du domaine, à bonne distance de toutes les limites, pour une intimité totale.
    La zone d'élevage est rejetée à l'angle nord-est, à plus de 40 m de la résidence, avec
    son propre accès routier depuis la voie publique.</p>
    <figure class="fig full"><img src="%%01_plan_masse_domaine.png%%" alt="Plan masse" data-cap="Plan masse du domaine — échelle 1/500">
      <figcaption><b>Plan 01/06 — Plan masse du domaine</b> (échelle 1/500). Entrée sécurisée avec
      portail coulissant automatique et poste de garde, allée d'accès, cour de retournement,
      cour avant paysagée, accès de service indépendant, villa R+2, garage 8 places, terrasse,
      piscine, jardin tropical, centrale solaire et domaine d'élevage isolé avec route propre.</figcaption></figure>
    <div class="grid2">
      <div class="card"><div class="tag">Entrée principale</div><h3>Monumentale et sécurisée</h3>
        <ul><li>Portail coulissant automatique monumental + auvent métallique éclairé</li>
        <li>Poste de contrôle / garde discret avec interphone vidéo et contrôle d'accès</li>
        <li>Allée d'accès longue de 45 m, bordée de massifs et de haies</li>
        <li>Cour de retournement diam. 14,4 m et parking visiteurs</li>
        <li>Chemins piétons dallés avec éclairage automatique (détection + crépusculaire)</li></ul></div>
      <div class="card"><div class="tag">Séparation des flux</div><h3>Cinq circulations distinctes</h3>
        <ul><li>Circulation familiale : allée principale → cour → hall</li>
        <li>Circulation invités : entrée monumentale → hall de réception → salons</li>
        <li>Circulation personnel : portail de service → sas → chaîne de service (technique → buanderie → arrière-cuisine → cuisine)</li>
        <li>Circulation véhicules : allée, retournement, garage 8 places, liaison couverte</li>
        <li>Circulation élevage : route dédiée longeant la limite est du terrain</li></ul></div>
    </div>
    <figure class="fig"><img src="%%render_09_entree_nuit.png%%" alt="Entrée de nuit" data-cap="Portail monumental et poste de garde, de nuit">
      <figcaption><b>Ambiance nocturne</b> — portail monumental, piliers en pierre avec éclairage
      LED, poste de garde et allée d'accès éclairée.</figcaption></figure>
  </div>
</section>

<!-- ================= ARCHITECTURE ================= -->
<section id="architecture">
  <div class="wrap">
    <div class="secnum">03 · Architecture de la villa</div>
    <h2>Contemporain, élégant, intemporel</h2>
    <p class="lead">Trois niveaux habitables (R+2), des lignes nettes, des volumes généreux,
    des doubles hauteurs, de grandes terrasses et balcons — avec une protection solaire
    adaptée au climat tropical : brise-soleil horizontaux, pergolas, casquettes de toiture
    et retraits vitrés.</p>
    <div class="grid4">
      <div class="card"><h3>Pierre naturelle</h3><p>Murs et soubassements en pierre massive, pérenne et fraîche.</p></div>
      <div class="card"><h3>Bois architectural</h3><p>Lames ajourées, pergolas, terrasses et menuiseries intérieures chaudes.</p></div>
      <div class="card"><h3>Béton architectonique</h3><p>Dalles, acrotères et éléments bruts de décoffrage soignés.</p></div>
      <div class="card"><h3>Métal bronze / noir</h3><p>Menuiseries aluminium thermolaqué, garde-corps, portails et luminaires.</p></div>
      <div class="card"><h3>Bandeau vitré RDC</h3><p>Grand vitrage continu uniquement au rez-de-chaussée ; étages en murs pleins (pierre + bois) percés de fenêtres — meilleure protection solaire. Verrières zénithales et passerelle vitrée.</p></div>
      <div class="card"><h3>Éclairage LED</h3><p>Architectural extérieur + indirect intérieur, scènes automatisées.</p></div>
      <div class="card"><h3>Double hauteur</h3><p>Hall monumental et salon principal culminant à 6,60 m.</p></div>
      <div class="card"><h3>Toit-terrasse</h3><p>Terrasse panoramique, centrale PV et verrières zénithales.</p></div>
    </div>
    <figure class="fig"><img src="%%render_02_salon_double_hauteur.png%%" alt="Salon double hauteur" data-cap="Salon principal en double hauteur, mur-rideau sur la piscine">
      <figcaption><b>Salon principal</b> — double hauteur 6,60 m, immense baie vitrée sur la
      piscine et le jardin, <b>grand écran mural 85"</b> sur un mur TV en pierre et noyer
      avec rétroéclairage LED, éclairage indirect, mobilier contemporain haut de gamme.</figcaption></figure>
    <div class="grid2">
      <figure class="fig" style="margin-top:26px"><img src="%%render_03_cuisine.png%%" alt="Cuisine" data-cap="Cuisine haut de gamme avec îlot monumental">
        <figcaption><b>Cuisine</b> — immense îlot central en pierre, électroménagers encastrés,
        accès direct salle à manger et arrière-cuisine séparée.</figcaption></figure>
      <figure class="fig" style="margin-top:26px"><img src="%%render_04_garage_showroom.png%%" alt="Garage showroom" data-cap="Garage privé 8 places façon showroom">
        <figcaption><b>Garage privé</b> — 8 places confortables, atelier, espace lavage,
        bornes EV, ventilation et baie « showroom ».</figcaption></figure>
    </div>
  </div>
</section>

<!-- ================= PLANS ================= -->
<section id="plans">
  <div class="wrap">
    <div class="secnum">04 · Plans d'architecture</div>
    <h2>Trois niveaux, une lecture limpide</h2>
    <p class="lead">Du hall monumental, la vue embrasse les salons, la salle à manger et le
    jardin. L'étage regroupe la suite parentale, le bureau et les chambres ; le second étage
    accueille les espaces premium : cinéma, jeux, sport et salon panoramique.
    Toutes les feuilles partagent les mêmes cotes et la même trame — cliquer sur une image
    pour l'agrandir.</p>

    <figure class="fig"><img src="%%02_plan_rdc.png%%" alt="Plan RDC" data-cap="Plan du rez-de-chaussée — échelle 1/100">
      <figcaption><b>Plan 02/06 — Rez-de-chaussée.</b> Hall monumental double hauteur (54 m²),
      salon principal double hauteur (50 m²) avec mur-rideau sud, salon familial (45 m²),
      salon de réception privé, salle à manger (35 m², 12 convives), grande cuisine avec îlot,
      pantry/office, arrière-cuisine, suite invités avec SDB et dressing, WC visiteurs,
      buanderie, cellier, local technique smart home, local personnel, sas et rangements.
      En annexe : garage 16 × 15,2 m (243 m²) avec 8 places, atelier, lavage, bornes EV,
      vitrine showroom et liaison couverte vers la villa ; terrasse, piscine, jacuzzi,
      pool house et cuisine extérieure en contexte.</figcaption></figure>

    <figure class="fig"><img src="%%03_plan_etage1.png%%" alt="Plan R+1" data-cap="Plan du premier étage — échelle 1/100">
      <figcaption><b>Plan 03/06 — Premier étage (R+1).</b> Suite parentale (chambre 47 m² avec
      salon privé intégré, SDB luxueuse 20 m² à double vasque, douche et baignoire îlot,
      dressing 17 m², dressing d'appoint), bureau personnel 44 m² directement relié à la suite
      (bibliothèque, espace réunion, mur d'écrans, isolation acoustique, climatisation
      indépendante), chambres 2, 3 et 4 avec SDB privées, mezzanine-salon familial (45 m²)
      reliée par passerelle vitrée au-dessus du hall, vides sur salon et hall.</figcaption></figure>

    <figure class="fig"><img src="%%04_plan_etage2.png%%" alt="Plan R+2" data-cap="Plan du deuxième étage — échelle 1/100">
      <figcaption><b>Plan 04/06 — Deuxième étage (R+2).</b> Salle de cinéma insonorisée (35 m²,
      10 places, écran 4K), salle de jeux (billard, jeux vidéo), salle de sport (45 m², clim
      indépendante) avec douches et casiers, salon privé panoramique (50 m²) sur le vide du
      salon avec balcon filant, bar/kitchenette, salle d'étude, lounge privé avec escalier
      extérieur vers la toiture-terrasse, chambres 5, 6 et 7 avec SDB, distribution éclairée
      par verrières zénithales.</figcaption></figure>

    <figure class="fig"><img src="%%05_elevation_coupe_toiture.png%%" alt="Élévation, coupe et toiture" data-cap="Élévation sud, coupe verticale A-A et plan de toiture">
      <figcaption><b>Planche 05/06 — Élévation sud, coupe A-A, toiture.</b> Élévation de la
      façade piscine (mur-rideau 3 niveaux, brise-soleil, pergola, balcon filant) ; coupe
      verticale sur l'axe salon/hall (double hauteur, passerelle, niveaux +0,75 / +3,40 /
      +6,60 / +9,80 / acrotère +11,00) ; plan de toiture : centrale PV 16 kWc, verrières
      zénithales, toiture-terrasse panoramique avec pergola et local technique CVC.</figcaption></figure>
  </div>
</section>

<!-- ================= MAQUETTE 3D ================= -->
<section id="maquette">
  <div class="wrap">
    <div class="secnum">05 · Maquette 3D</div>
    <h2>Une maquette cohérente avec les plans</h2>
    <p class="lead">La maquette isométrique du domaine est construite sur les mêmes cotes que
    les plans 2D : emprise villa 23 × 17 m, garage 16 × 15,2 m, piscine 13,6 × 4,3 m, allée
    d'accès, cour de retournement, jardin, centrale solaire et zone d'élevage avec son accès
    routier propre. Les mêmes relations spatiales sont conservées entre tous les éléments.</p>
    <figure class="fig"><img src="%%06_maquette_3d_domaine.png%%" alt="Maquette 3D" data-cap="Maquette 3D isométrique du domaine — vue aérienne sud-ouest">
      <figcaption><b>Planche 06/06 — Maquette 3D isométrique (vue aérienne sud-ouest).</b>
      Villa R+2 avec toit-terrasse et panneaux PV, garage, piscine à débordement, jacuzzi,
      pool house, pergolas, jardin tropical, voirie et clôture, champ solaire + local
      énergie, domaine d'élevage (bâtiment de production, stockage, réserve d'eau,
      vétérinaire, administration, quai de chargement, enclos extérieur, solaire dédié).</figcaption></figure>
  </div>
</section>

<!-- ================= ESPACES SIGNATURE ================= -->
<section id="espaces">
  <div class="wrap">
    <div class="secnum">06 · Espaces signature</div>
    <h2>Le bureau du Studio Viral · la salle à manger · les chambres · l'élevage</h2>
    <p class="lead">Quatre espaces clés du domaine, présentés en détail : le bureau-studio de
    création, la grande salle à manger de réception, un aperçu des chambres familiales et
    l'intérieur des bâtiments d'élevage.</p>
    <div class="grid2">
      <figure class="fig" style="margin-top:26px"><img src="%%render_12_bureau_studio.png%%" alt="Bureau Le Studio Viral" data-cap="Bureau personnel — LE STUDIO VIRAL : développement, 3D, ebooks">
        <figcaption><b>Bureau personnel — LE STUDIO VIRAL</b> (44 m², R+1, adjacent à la suite
        parentale). Grand bureau double écran, station dev 4 écrans (web & mobile), tablette
        graphique pour l'animation 3D, bibliothèque + ebooks, espace réunion/visio,
        isolation acoustique, climatisation indépendante et réseau dédié.</figcaption></figure>
      <figure class="fig" style="margin-top:26px"><img src="%%render_13_salle_a_manger.png%%" alt="Salle à manger" data-cap="Grande salle à manger — 12 convives, vue jardin">
        <figcaption><b>Grande salle à manger</b> (35 m²) — table en noyer pour 12 convives,
        lustre sculptural, cave à vin intégrée, vue directe sur le jardin et la piscine,
        service direct depuis la cuisine via le pantry.</figcaption></figure>
    </div>
    <div class="grid2">
      <figure class="fig" style="margin-top:26px"><img src="%%render_14_chambre.png%%" alt="Chambre familiale" data-cap="Aperçu des chambres — suite familiale type (chambres 2 à 7)">
        <figcaption><b>Aperçu des chambres</b> — toutes les chambres (2 à 7) suivent le même
        standard : lit king ou double, dressings intégrés, bureau d'appoint, SDB privée,
        lumière naturelle et ventilation croisée adaptées au climat tropical.</figcaption></figure>
      <figure class="fig" style="margin-top:26px"><img src="%%render_15_elevage_interieur.png%%" alt="Intérieur de l'élevage" data-cap="Intérieur d'un bâtiment d'élevage — automatisation complète">
        <figcaption><b>Intérieur des bâtiments d'élevage</b> — allée de service centrale,
        cages sur supports galvanisés, distribution automatique de nourriture (trémies +
        vis), abreuvoirs automatiques, ventilation asservie, éclairage LED, sol drainant —
        hygiène et productivité maximales, pilotées depuis le local technique.</figcaption></figure>
    </div>
  </div>
</section>

<!-- ================= RENDERS ================= -->
<section id="renders">
  <div class="wrap">
    <div class="secnum">07 · Vues d'ambiance</div>
    <h2>Galerie de rendus</h2>
    <p class="lead">Dix vues réalistes illustrent l'atmosphère du domaine : extérieurs,
    intérieurs, garage et zone d'élevage. Cliquer sur une vignette pour l'ouvrir en plein
    écran (flèches ← → et Échap).</p>
    <div class="gallery" id="gal">
      <div class="gitem"><img src="%%render_01_villa_piscine.png%%" data-cap="Façade sud — vitrage uniquement au RDC, étages en murs pleins, piscine à débordement"><div class="cap">Façade piscine au crépuscule</div></div>
      <div class="gitem"><img src="%%render_06_aerienne.png%%" data-cap="Vue aérienne complète du domaine"><div class="cap">Vue aérienne du domaine</div></div>
      <div class="gitem"><img src="%%render_09_entree_nuit.png%%" data-cap="Entrée monumentale de nuit"><div class="cap">Entrée monumentale, de nuit</div></div>
      <div class="gitem"><img src="%%render_02_salon_double_hauteur.png%%" data-cap="Salon principal — double hauteur, grand écran mural 85 pouces"><div class="cap">Salon principal + grand écran 85"</div></div>
      <div class="gitem"><img src="%%render_12_bureau_studio.png%%" data-cap="Bureau — LE STUDIO VIRAL : dev web & mobile, animation 3D, ebooks"><div class="cap">Bureau Le Studio Viral</div></div>
      <div class="gitem"><img src="%%render_13_salle_a_manger.png%%" data-cap="Grande salle à manger — 12 convives"><div class="cap">Grande salle à manger</div></div>
      <div class="gitem"><img src="%%render_14_chambre.png%%" data-cap="Aperçu des chambres familiales"><div class="cap">Aperçu des chambres</div></div>
      <div class="gitem"><img src="%%render_15_elevage_interieur.png%%" data-cap="Intérieur des bâtiments d'élevage — automatisation"><div class="cap">Intérieur de l'élevage</div></div>
      <div class="gitem"><img src="%%render_03_cuisine.png%%" data-cap="Cuisine — îlot monumental"><div class="cap">Grande cuisine contemporaine</div></div>
      <div class="gitem"><img src="%%render_07_suite_parentale.png%%" data-cap="Suite parentale — chambre et salon privé"><div class="cap">Suite parentale</div></div>
      <div class="gitem"><img src="%%render_10_sdb_parentale.png%%" data-cap="Salle de bain parentale — baignoire îlot"><div class="cap">Salle de bain parentale</div></div>
      <div class="gitem"><img src="%%render_08_cinema.png%%" data-cap="Salle de cinéma privée"><div class="cap">Cinéma privé</div></div>
      <div class="gitem"><img src="%%render_04_garage_showroom.png%%" data-cap="Garage showroom 8 places"><div class="cap">Garage showroom 8 places</div></div>
      <div class="gitem"><img src="%%render_05_elevage.png%%" data-cap="Zone d'élevage moderne isolée"><div class="cap">Domaine d'élevage</div></div>
    </div>
  </div>
</section>

<!-- ================= TECHNIQUE ================= -->
<section id="technique">
  <div class="wrap">
    <div class="secnum">08 · Technique & automatisation</div>
    <h2>Smart home, énergie, sécurité, élevage intelligent</h2>
    <div class="grid2">
      <div class="card"><div class="tag">Smart home</div><h3>Résidence intelligente</h3>
        <ul><li>Éclairage, climatisation, volets, rideaux, portes et serrures automatisés</li>
        <li>Portail, garage, piscine, jacuzzi et arrosage pilotés</li>
        <li>Musique multiroom, vidéosurveillance, alarme et contrôle d'accès centralisés</li>
        <li>Réseau filaire complet (cat. 6A + fibre) et Wi-Fi maillé dans toute la propriété</li>
        <li>Application mobile unique + commandes vocales (scènes et plannings)</li></ul></div>
      <div class="card"><div class="tag">Énergie</div><h3>Architecture résiliente</h3>
        <ul><li>Centrale PV toiture (16 kWc) + champ solaire au sol + parc élevage</li>
        <li>Batteries de stockage et gestion intelligente de l'énergie</li>
        <li>Raccordement réseau + groupe électrogène de secours avec basculement automatique</li>
        <li>Réserve d'eau, récupération pluviale, gestion intelligente de l'eau</li>
        <li>Climatisation à haut rendement par zones, protections solaires passives</li></ul></div>
      <div class="card"><div class="tag">Sécurité</div><h3>Protection périmétrique</h3>
        <ul><li>Clôture élégante et sécurisée sur tout le pourtour (670 m linéaires)</li>
        <li>Vidéosurveillance périphérique, caméras d'entrée, détecteurs de mouvement</li>
        <li>Interphone vidéo, contrôle d'accès par badges/biométrie, portail automatique</li>
        <li>Détecteurs de fumée et détection de fuite d'eau, alarme anti-intrusion</li>
        <li>Éclairage de sécurité et accès séparés visiteurs / famille / personnel</li></ul></div>
      <div class="card"><div class="tag">Élevage</div><h3>Automatisation complète</h3>
        <ul><li>Distribution automatique de nourriture et d'eau, ventilation et brumisation asservies</li>
        <li>Contrôle température/humidité, éclairage automatique, surveillance vidéo</li>
        <li>Détection d'anomalies et alertes, alimentation solaire dédiée, gestion centralisée</li>
        <li>Logiciel de suivi : reproduction, naissances, croissance, alimentation, mortalité, stocks, production, ventes, performances</li>
        <li>Bâtiments : production, reproduction, maternité, jeunes, engraissement, stockage, réserve d'eau, local technique, nettoyage, vétérinaire, matériel, administratif, quai de chargement</li></ul></div>
    </div>
  </div>
</section>

<!-- ================= PROGRAMME ================= -->
<section id="programme">
  <div class="wrap">
    <div class="secnum">09 · Programme des surfaces</div>
    <h2>Chiffres clés du projet</h2>
    <table>
      <tr><th>Élément</th><th>Dimension / Surface</th><th>Observations</th></tr>
      <tr><td><b>Terrain du domaine</b></td><td>130 × 100 m — 13 000 m²</td><td>Entièrement clos, jardin paysagé, irrigation automatique</td></tr>
      <tr><td><b>Emprise villa (R+2)</b></td><td>23 × 17 m — 391 m²</td><td>SHON ≈ 1 040 m² (RDC 391 + R+1 255 + R+2 391)</td></tr>
      <tr><td><b>Hall monumental</b></td><td>54 m² — h = 6,60 m</td><td>Escalier architectural, ascenseur, WC visiteurs</td></tr>
      <tr><td><b>Salon principal</b></td><td>50 m² — double hauteur</td><td>Bandeau vitré RDC sur piscine + grand écran mural 85"</td></tr>
      <tr><td><b>Salon familial (RDC) / mezzanine (R+1)</b></td><td>45 m² / 45 m²</td><td>Connecté au jardin / bibliothèque + passerelle vitrée</td></tr>
      <tr><td><b>Salle à manger</b></td><td>35 m²</td><td>12 convives, vue jardin, service direct cuisine</td></tr>
      <tr><td><b>Cuisine + pantry + arrière-cuisine</b></td><td>15 + 20 + 11 m²</td><td>Îlot central, électroménagers encastrés, chaîne de service</td></tr>
      <tr><td><b>Suite parentale</b></td><td>≈ 108 m²</td><td>Chambre + salon privé (47), SDB (20), dressing (17), penderie (13), terrasse/balcons</td></tr>
      <tr><td><b>Bureau personnel</b></td><td>44 m²</td><td>LE STUDIO VIRAL — dev web & mobile, animation 3D, ebooks — station 4 écrans, réunion/visio, adjacent à la suite</td></tr>
      <tr><td><b>Chambres 2-7 (6 suites)</b></td><td>13 à 26 m² chacune</td><td>Toutes avec SDB privée et dressing</td></tr>
      <tr><td><b>Suite invités (RDC)</b></td><td>≈ 23 m²</td><td>Accès discret depuis l'entrée, intimité préservée</td></tr>
      <tr><td><b>Cinéma / Jeux / Sport (R+2)</b></td><td>35 / 39 / 45 m²</td><td>Salon panoramique 50 m² + balcon filant</td></tr>
      <tr><td><b>Garage privé</b></td><td>16 × 15,2 m — 243 m²</td><td>8 places, atelier, lavage, outils, bornes EV, showroom</td></tr>
      <tr><td><b>Piscine à débordement</b></td><td>13,6 × 4,3 m — 58 m²</td><td>Plage, jacuzzi, douche extérieure, pool house, bar, BBQ, pergola</td></tr>
      <tr><td><b>Centrale solaire</b></td><td>16 kWc toiture + champ au sol</td><td>Batteries + groupe de secours (local technique extérieur)</td></tr>
      <tr><td><b>Domaine d'élevage</b></td><td>Zone 36 × 28 m — ≈ 1 000 m²</td><td>≈ 500 m² bâtis — accès routier propre, à 40 m de la villa</td></tr>
    </table>
    <div class="note">
      <h3>⚠ Note importante</h3>
      <p>Il s'agit d'une <b>conception architecturale conceptuelle</b>. Les dimensions, la
      structure, les fondations, les réseaux, les normes de sécurité, les règles d'urbanisme
      et les contraintes du terrain devront être vérifiés et adaptés par un architecte et des
      ingénieurs locaux avant toute construction. Les rendus sont des images d'ambiance
      générées par IA, à visée illustrative.</p>
    </div>
  </div>
</section>

<!-- ================= BUDGET ================= -->
<section id="budget">
  <div class="wrap">
    <div class="secnum">10 · Budget estimatif</div>
    <h2>Combien coûte le domaine ?</h2>
    <p class="lead">Estimation conceptuelle établie sur des prix unitaires Bénin 2026
    (1 € = 655,957 FCFA), hors terrain. Détail complet, hypothèses, coûts d'exploitation
    et recommandations dans le classeur <b>07_budget_estimation.xlsx</b>.</p>
    <table>
      <tr><th>Poste</th><th>Sc. A — Haut standing</th><th>Sc. B — Luxe cible ★</th><th>Sc. C — Ultra-luxe</th></tr>
      <tr><td><b>Villa R+2 (1 040 m²)</b></td><td>572 M FCFA</td><td><b>780 M FCFA</b> (750 000/m²)</td><td>988 M FCFA</td></tr>
      <tr><td><b>Garage 8 places (243 m²)</b></td><td>85 M</td><td><b>109 M</b> (450 000/m²)</td><td>134 M</td></tr>
      <tr><td><b>Piscine, pool house, terrasses</b></td><td>26 M</td><td><b>32 M</b></td><td>40 M</td></tr>
      <tr><td><b>Clôture, portails, voirie</b></td><td>34 M</td><td><b>44 M</b></td><td>54 M</td></tr>
      <tr><td><b>Paysage 13 000 m² + irrigation</b></td><td>20 M</td><td><b>26 M</b></td><td>32 M</td></tr>
      <tr><td><b>Énergie (PV + batteries + groupe)</b></td><td>38 M</td><td><b>45 M</b></td><td>55 M</td></tr>
      <tr><td><b>Eau (forage, réserve, traitement)</b></td><td>12 M</td><td><b>15 M</b></td><td>18 M</td></tr>
      <tr><td><b>Smart home, réseau, sécurité</b></td><td>28 M</td><td><b>35 M</b></td><td>42 M</td></tr>
      <tr><td><b>Élevage : bâtiments 500 m² + automatisation + équipements + logiciel</b></td><td>190 M</td><td><b>226 M</b></td><td>288 M</td></tr>
      <tr><td><b>Mobilier & équipements (cuisine, cinéma, sport, EV)</b></td><td>117 M</td><td><b>150 M</b></td><td>198 M</td></tr>
      <tr><td><b>Études & permis</b></td><td>4 M</td><td><b>5 M</b></td><td>6 M</td></tr>
      <tr><td><b>Honoraires (10 %) + Aléas (12 %)</b></td><td>261 M</td><td><b>341 M</b></td><td>430 M</td></tr>
      <tr><td style="background:#f3e7cc;font-weight:700">TOTAL INVESTISSEMENT (hors terrain)</td>
          <td style="background:#f3e7cc;font-weight:700">≈ 1,39 Md FCFA<br>≈ 2,11 M€</td>
          <td style="background:#f3e7cc;font-weight:700">≈ 1,81 Md FCFA<br>≈ 2,76 M€</td>
          <td style="background:#f3e7cc;font-weight:700">≈ 2,28 Md FCFA<br>≈ 3,48 M€</td></tr>
    </table>
    <div class="grid2">
      <div class="card"><div class="tag">Coûts annuels</div><h3>Exploitation du domaine</h3>
        <ul><li>Personnel (résidence + élevage) : ≈ 18 M FCFA/an</li>
        <li>Énergie, entretien, assurances, consommables : ≈ 32 M FCFA/an</li>
        <li>Total ≈ <b>50 M FCFA/an</b> (≈ 76 000 €/an)</li>
        <li>Recettes élevage potentielles : 120 – 180 M FCFA/an bruts</li></ul></div>
      <div class="card"><div class="tag">Maîtrise du budget</div><h3>Points clés</h3>
        <ul><li>Phasage 24 – 30 mois (études → clos couvert → finitions → élevage)</li>
        <li>Appels d'offres (3 devis minimum/lot) + bureau de contrôle indépendant</li>
        <li>Contrats à prix ferme, retenue de garantie 5 %, pénalités de retard</li>
        <li>Terrain non inclus : 15 000 – 60 000 FCFA/m² à Abomey-Calavi selon le quartier</li></ul></div>
    </div>
    <div class="note">
      <h3>⚠ Avertissement budgétaire</h3>
      <p>Estimation <b>conceptuelle indicative</b> (base prix 2026) : elle devra être affinée
      par un économiste de la construction local (métrés + DPGF) après les études d'exécution,
      puis par des appels d'offres. L'inflation des matériaux importés et les variations du
      change peuvent faire évoluer ces montants de ± 15 %.</p>
    </div>
  </div>
</section>

<footer>
  <div class="wrap">
    <span>VILLA HORIZON — Domaine privé contemporain · Abomey-Calavi, Bénin</span>
    <span>Dossier conceptuel : plan masse · plans RDC/R+1/R+2 · élévation & coupe · maquette 3D · rendus</span>
  </div>
</footer>

<!-- lightbox -->
<div class="lb" id="lb">
  <button class="close" onclick="closeLb()">✕</button>
  <button class="prev" onclick="navLb(-1)">‹</button>
  <button class="next" onclick="navLb(1)">›</button>
  <img id="lbimg" src="" alt="">
  <div class="lcap" id="lbcap"></div>
</div>

<script>
  var items = Array.prototype.slice.call(document.querySelectorAll('img[data-cap]'));
  var idx = 0;
  function openLb(i){ idx = i; var it = items[i];
    document.getElementById('lbimg').src = it.src;
    document.getElementById('lbcap').textContent = it.getAttribute('data-cap');
    document.getElementById('lb').classList.add('open'); }
  function closeLb(){ document.getElementById('lb').classList.remove('open'); }
  function navLb(d){ openLb((idx + d + items.length) % items.length); }
  items.forEach(function(it, i){ it.addEventListener('click', function(){ openLb(i); }); });
  document.getElementById('lb').addEventListener('click', function(e){
    if (e.target === this) closeLb(); });
  document.addEventListener('keydown', function(e){
    if (!document.getElementById('lb').classList.contains('open')) return;
    if (e.key === 'Escape') closeLb();
    if (e.key === 'ArrowLeft') navLb(-1);
    if (e.key === 'ArrowRight') navLb(1);
  });
</script>
</body>
</html>
"""

for k, v in IM.items():
    TPL = TPL.replace("%%{}%%".format(k), v)

out = os.path.join(ROOT, "presentation.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(TPL)
print("OK presentation.html", round(os.path.getsize(out) / 1e6, 2), "Mo")
