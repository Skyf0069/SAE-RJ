# 📝 Journal d'avancement

## 07/12/2026 (9) · Nom de l'appli (LINRJ) + thème Skynium authentique

- L'application s'appelle **LINRJ** (Linux Rayane Jonathan), nom provisoire, affiché dans l'en-tête.
- Thème repris de **skynium.fr** : `style.css` et `logo.png` **téléchargés et servis en local** (`app/static/skynium/`), donc l'appli garde l'allure Skynium **sans dépendance réseau** (reste déployable). Par-dessus, une **couche DESPRO** (`static/css/despro.css`) pour le tableau de bord. En-tête DESKY authentique (logo + nom + menu), onglet actif en rose.

## 07/12/2026 (8) · Squelette Flask monté (C2)

- Dossier **`code/`** créé : squelette Flask qui **démarre** (`python run.py` → http://127.0.0.1:5000/), structure calquée sur le TP3 de R309 (`create_app`, `config.py`, `run.py`, un module/blueprint par domaine : accueil, auth, serveurs, montages, stats, utilisateurs).
- **Modèle de base** : 5 tables SQLAlchemy (privilèges, rôles, utilisateurs, serveurs, montages) en `Mapped`/`mapped_column`, SQLite pour l'instant.
- **Contrat de collecte** posé via `app/collecte_factice.py` (fausses données : `ip_valide`, `ping`, `montages_disponibles`, `statistiques`, `ServeurInjoignable`) → le web avance sans les VM de Rayane.
- **Thème DESPRO autonome** (CSS local, pas de dépendance à skynium.fr ni UNIFY, car l'appli doit être déployable) : en-tête violet `#1D0469`, onglets, tuiles de chiffres, cartes. Vérifié : pages accueil et modules en 200.
- Fonctionnalités **volontairement vides** (le prof ajoute les contraintes au fil de l'eau).

## 07/12/2026 (7) · Stratégie : préparer les fondations, pas tout le code

- **Le prof ajoutera des contraintes en cours de route** : on ne code **pas** l'appli complète maintenant. On prépare seulement les **fondations stables** (qui ne seront pas à refaire) : squelette Flask (application factory, blueprints vides, config), **contrat de l'interface de collecte** (C1), modèle de données de base, collecte **factice** pour avancer sans les VM.
- Les **fonctionnalités** (users, serveurs, montages, stats, garde-fous) attendent, pour s'adapter aux contraintes du prof au fur et à mesure.
- Rappel : **Rayane** fait les **VM** (tâche R1, architecture de test) ; elle est en retard.

## 04/12/2026 (6) · Fiche de rendez-vous, architecture du TP3 de R309, nouveau planning

- Rendez-vous avec M. Würbel le **mardi 08/12/2026** : Jonathan pose les questions en face, le mail n'est pas envoyé. Nouvelle fiche à imprimer [rdv-2026-12-08.md](rdv-2026-12-08.md) (avancement honnête, puis questions dans l'ordre de priorité avec une case pour la réponse) ; [mail-prof.md](mail-prof.md) marqué « non envoyé »
- Code du TP3 de R309 reçu (`sources/TP3_R309/`, 3 versions). [architecture.md](architecture.md) repris pour suivre exactement `app_produits/` : `config.py`, `run.py`, `create_app`, un dossier par module avec sa liste `blueprints`, modèles `Mapped` / `mapped_column` avec méthodes statiques ; arborescence prévue dans `code/` (proposé, à confirmer)
- Le TP3 utilise **MariaDB**, l'équipe avait retenu **SQLite** : non tranché, nouvelle question **Q27** (🔴) ; Q4 repassée en 🟠 ; tableau de ce que chaque choix change dans [architecture.md](architecture.md) et [plan-jonathan.md](plan-jonathan.md)
- [plan-jonathan.md](plan-jonathan.md) refait (version 2) : version minimum d'après le sujet, bonus (J11), essentiel **avant le 20/12 et après le 04/01**, vacances en marge facultative ; Jonathan ≈ 34 h minimum + 4 h de bonus
- [repartition.md](repartition.md) et [repartition.csv](repartition.csv) : dates et charges de J1 à J10 revues, nouvelle tâche J11 (bonus) ; C1, C2, C3 et tâches de Rayane inchangées (à revoir avec lui)
- [site/statistiques-disque.html](site/statistiques-disque.html) (non publiée) : calendrier mis à jour, « SQLite ou MariaDB »

## 04/12/2026 (5) · Plan de Jonathan pour le rendez-vous avec M. Würbel

- [plan-jonathan.md](plan-jonathan.md) : état honnête (conception finie, **aucun code encore**, mail pas envoyé), étapes de la partie de Jonathan (web + base) avec livrables, dépendances et échéances semaine par semaine jusqu'au rendu supposé vers le 15/01/2027, ce que Jonathan attend de Rayane et quand, 6 points à montrer au prof et les questions 🔴 (Q7 à Q11) à poser en face
- Bloquants pour démarrer le code : code du TP3 de R309, choix du dépôt de code, réponses du prof
- [repartition.md](repartition.md) et [repartition.csv](repartition.csv) : échéances de C1, C2 et J1 à J9 décalées (code à partir du 07/12, pages pendant les vacances avec une collecte factice) ; nouvelle tâche **J10** (brancher la vraie collecte, 07/01/2027, 2 h) ; tâches de Rayane inchangées

## 04/12/2026 (4) — Questions pour M. Würbel

- Bilan des questions Q1-Q6 : Q4 et Q5 répondues ; Q1, Q2, Q3 et Q6 seulement côté équipe (date exacte, validation du prof, rendu encore à demander). Le brouillon de mail du 04/11 n'avait pas été envoyé
- 20 questions numérotées Q7 à Q26 dans [QUESTIONS.md](QUESTIONS.md), classées 🔴 bloquant (5) · 🟠 important (9) · 🟢 confort (6), chacune avec sa raison : rendu et date, déploiement évalué, architecture de test à livrer, validation de la collecte SSH, évaluation individuelle, gestion des utilisateurs, ajouts de l'équipe, historique…
- [mail-prof.md](mail-prof.md) réécrit : mail prêt à envoyer par Jonathan (questions bloquantes et importantes, 13 points)

## 04/11/2026 (3) — Page du site

- [site/statistiques-disque.html](site/statistiques-disque.html) : page HUBJ-R Projects (fonctions, droits, architecture, garde-fous, calendrier, avancement, équipe) ; lien STATS DISQUE ajouté aux pages Data Center et Escape Game

## 04/11/2026 (2) — Réponses de Jonathan

- Rendu mi-janvier → échéances ajoutées à la répartition ; machines virtuelles QamU ; SQLite retenue
- Collecte par SSH avec compte dédié, clé dédiée et commande forcée, comme au TP5 de R202
- 14 garde-fous ajoutés au cahier des charges (partie 8) ; brouillon de mail au prof pour les questions restantes

## 04/11/2026 (1) — Mise en place du dossier

- Sujet (objectifs et présentation détaillée) et TP de R202 (fstab, sauvegardes, environnement web) rangés dans `sources/`
- Cahier des charges : exigences du sujet et notes de Jonathan (droits vérifiés sur chaque URL, premier admin à l'installation, garde-fou du dernier admin, ping à l'ajout, nom du serveur affiché, info synthétique, déploiement + documentation)
- Architecture proposée (Flask + SQLAlchemy + blueprints, collecte par SSH), interface entre les parties de Jonathan et de Rayane, répartition équilibrée des tâches
