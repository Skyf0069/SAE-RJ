# 💽 LINRJ · Statistiques disque centralisées

> **LINRJ** = Linux Rayane Jonathan (nom de l'application, provisoire).

Squelette Flask de la SAÉ 3.02, structure calquée sur le TP3 de R309.
**Fondations seulement** : l'appli démarre et affiche l'accueil ; les fonctionnalités s'ajoutent ensuite (le prof précise les contraintes au fil de l'eau).

## Lancer en local
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py
# puis ouvrir http://127.0.0.1:5000/
```

## Structure
- `run.py` lance l'appli · `config.py` la configuration (base, secret)
- `app/__init__.py` : `create_app()`, branche les modules (blueprints)
- `app/models/` : les 5 tables (privilèges, rôles, utilisateurs, serveurs, montages)
- `app/auth · serveurs · montages · stats · utilisateurs` : un module par domaine (vides pour l'instant)
- `app/collecte_factice.py` : fausses données (contrat de l'interface de collecte, côté Rayane)
- `app/templates/base.html` : gabarit commun · **thème Skynium (DESKY) + couche DESPRO**, servis en **local** (`app/static/skynium/style.css` et `logo.png` téléchargés de skynium.fr) → aucune dépendance réseau, l'appli reste déployable

Base de données : **MariaDB en cible** (décidé avec Rayane ; défini par `STATS_DB_URI`). Pour développer le web en local, **SQLite** suffit (même code, seule l'adresse change dans `config.py`).
