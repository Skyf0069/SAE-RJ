# 💽 SAÉ 3.02 · Applications communicantes : statistiques disque centralisées

Application **web d'administration** (Python, Flask, SQLAlchemy) qui affiche l'occupation des partitions de plusieurs serveurs GNU/Linux, avec gestion des serveurs, des points de montage suivis et des utilisateurs. Enseignant : **Éric Würbel**.

**Équipe** : Jonathan BALBAS (web + base de données) · Rayane OUERTANI (Python, collecte, déploiement).

| Fichier | Contenu |
|---|---|
| **[code/](code/)** | L'application (Flask, SQLAlchemy) et ses 86 tests · [guide du code](code/GUIDE-DU-CODE.md) |
| **[installation/](installation/)** | Scripts : machine application (`application/`) et machines suivies (`serveur-suivi/`) |
| **[guides/](guides/)** | À rendre : [guide d'installation](guides/guide-installation.pdf) et [guide d'utilisation](guides/guide-utilisation.pdf) (PDF et Markdown) |
| [cahier-des-charges.md](cahier-des-charges.md) | Exigences du sujet et de l'équipe, numérotées |
| [architecture.md](architecture.md) | Architecture calquée sur le TP3 de R309, modèle de données, SQLite ou MariaDB, interface entre les deux parties |
| [repartition.md](repartition.md) · [repartition.csv](repartition.csv) | Tâches de chacun, à charge égale (pour HUBJ Teams) |
| [plan-jonathan.md](plan-jonathan.md) | Plan de la partie de Jonathan jusqu'au rendu : version minimum, bonus, planning (essentiel avant le 20/12 et après le 04/01) |
| [rdv-2026-12-08.md](rdv-2026-12-08.md) | Fiche à imprimer pour le rendez-vous avec M. Würbel du mardi 08/12/2026 |
| [briefing-rayane.md](briefing-rayane.md) | Contexte complet de la SAÉ à transmettre à l'assistant de Rayane (sa partie, le contrat d'interface) |
| [QUESTIONS.md](QUESTIONS.md) · [mail-prof.md](mail-prof.md) | Points à clarifier ; mail à M. Würbel (non envoyé, remplacé par le rendez-vous) |
| [JOURNAL.md](JOURNAL.md) | Journal d'avancement |
| [site/statistiques-disque.html](site/statistiques-disque.html) | Page du projet sur le site Skynium HUBJ-R Projects |
| [sources/](sources/) | Sujet (objectifs et présentation détaillée), TP de R202 utiles (fstab, sauvegardes, environnement web), code du TP3 de R309 (`TP3_R309/`) |

## Le sujet en bref

- **Travail demandé** : une architecture de test qui reproduit en petit le réseau de l'entreprise, et l'application web de consultation centralisée.
- **Facilement déployable** : installable sur une machine quelconque, et configurable.
- **Base technique imposée** : TP3 de R309, avec un modèle ORM **SQLAlchemy** et des **blueprints** Flask.
- **Notions mobilisées** : programmation orientée objet et événementielle, système et administration, réseau.
