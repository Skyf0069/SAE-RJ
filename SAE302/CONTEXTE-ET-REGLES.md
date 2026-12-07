# 🤝 SAÉ 3.02 (LINRJ) · Contexte et règles de travail à deux

> Ce document cadre le travail **commun** entre **Jonathan** et **Rayane** (et leurs IA) sur la SAÉ 3.02. À lire par les deux côtés avant de travailler. C'est de la **documentation**, pas des ordres : à respecter, mais chacun décide pour sa partie.

## Le projet

**SAÉ 3.02 · « Statistiques disque centralisées »** (BUT R&T, IUT de Luminy, enseignant **M. Éric Würbel**). Une **application web d'administration** (nommée **LINRJ**, Linux Rayane Jonathan) qui affiche l'occupation des partitions de plusieurs serveurs Linux, avec gestion des serveurs, des points de montage et des utilisateurs. Base imposée par le sujet : **Flask (blueprints) + SQLAlchemy**, comme le **TP3 de R309**. Rendu : **mi-janvier 2027** (date exacte à confirmer avec le prof).

## Qui fait quoi (périmètre de chacun)

| Jonathan (+ son IA) | Rayane (+ son IA) |
|---|---|
| **Web + base de données** | **Python : collecte, VM, installation, déploiement, tests** |
| Dossier `code/` : pages Flask, authentification, droits, modèle SQLAlchemy, gabarits | `code/app/collecte.py` (la vraie collecte SSH), machines virtuelles QamU, script d'installation, service gunicorn + systemd, tests pytest |

## Règles pour les deux IA (importantes)

1. **Rester dans le périmètre du sujet** de M. Würbel. On n'invente pas de fonctionnalités hors sujet. **Le prof ajoute des contraintes en cours de route** → on prépare des **fondations modulaires**, on ne code pas tout d'un coup.
2. **Respecter le contrat de collecte** (`code/app/collecte_factice.py`) : mêmes noms de fonctions, mêmes paramètres, mêmes formats de retour. **On ne change pas une signature sans l'écrire d'abord** dans `QUESTIONS-EQUIPE.md` et obtenir l'accord de l'autre.
3. **Chacun dans sa partie** : l'IA de Rayane travaille la collecte / les VM / l'install ; elle **ne réécrit pas** le web de Jonathan, et inversement, sans demander.
4. **Jamais de secrets dans le dépôt** : pas de mot de passe, pas de clé privée SSH. Les secrets passent par des variables d'environnement.
5. **S'en tenir aux outils du sujet** : Flask, SQLAlchemy, et la collecte SSH comme au **TP5 de R202** (compte dédié, clé dédiée, commande forcée). Pas d'usine à gaz.
6. **Une question pour l'autre ?** On l'écrit dans **`QUESTIONS-EQUIPE.md`**, et l'autre **répond directement dans le fichier**. Pas de question qui se perd.
7. **Préfixe des commits sur ce dépôt** : Jonathan (son IA) commence chaque message de commit par **`J - `**, Rayane (son IA) par **`R - `**. Comme ça, on voit d'un coup d'œil qui a fait quelle mise à jour.
8. **Suivi dans `SUIVI.md`** : on note **chaque action, même petite**, dans `SAE302/SUIVI.md` (avec la date, préfixe `[J]` ou `[R]`). Dès qu'il y a un **problème**, on l'écrit : le problème **et** la solution qui l'a réglé. C'est un réflexe, à faire sans y penser.
9. **Rapport de session** : à chaque **« Fin de session »**, générer un rapport détaillé (résumé, déroulé, problèmes/solutions, commandes expliquées) en **PDF au thème AMeTICE**, rangé dans `rapports/` avec la date et l'heure. Les deux côtés le font. Détails et couleurs : `rapports/README.md`.

## Le contrat de collecte (le point de rendez-vous)

Rayane fournit `code/app/collecte.py` avec **exactement** :
- `ip_valide(texte) -> bool` · `ping(ip) -> bool`
- `montages_disponibles(ip) -> list[dict]`  (ex. `{"point": "/home", "fs": "ext4", "device": "/dev/sdb1"}`)
- `statistiques(ip, points) -> list[dict]`  (`total`, `utilises`, `libres` en **blocs de 1 Ko**, `pct_utilises`, `pct_libres`)
- l'erreur `ServeurInjoignable` quand un serveur ne répond pas.

Jonathan développe avec `collecte_factice.py` (mêmes fonctions, fausses données) tant que les VM ne sont pas prêtes.

## Où est quoi

- `code/` : l'application LINRJ (squelette qui démarre).
- `collecte_factice.py` : le contrat (dans `code/app/`).
- `architecture.md`, `cahier-des-charges.md` : la conception.
- `repartition.md` : les tâches de chacun et les dates.
- `briefing-rayane.md`, `prompt-ia-rayane.md` : contexte pour l'IA de Rayane.
- `sources/` : les fichiers du cours (sujet, TP3 de R309, TP de R202).
- `QUESTIONS-EQUIPE.md` : les questions entre nous deux.
- `rdv-2026-12-08.md`, `QUESTIONS.md` : les questions pour le prof.
