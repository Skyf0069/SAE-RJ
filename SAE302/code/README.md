# 💽 LINRJ · Statistiques disque centralisées

> **LINRJ** = Linux Rayane Jonathan. Application Flask de la SAÉ 3.02, structure du TP3 de R309 (blueprints, SQLAlchemy).

- **Installer pour de vrai** (MariaDB, service, collecte SSH) : [guide d'installation](../guides/guide-installation.md)
- **Utiliser** : [guide d'utilisation](../guides/guide-utilisation.md)
- **Comprendre le code** : [GUIDE-DU-CODE.md](GUIDE-DU-CODE.md)

## Lancer sur son PC (SQLite et fausses données)

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
flask --app run creer-admin
STATS_DEBUG=1 python run.py
```

Puis ouvrir http://127.0.0.1:5000/.

## Lancer les tests

```bash
python -m pytest
```

86 tests, environ 3 secondes : droits de chaque rôle sur chaque page, garde-fous, IP, montages, lecture de `fstab` et `df`, installation.

## Changer de collecte

`STATS_COLLECTE` dans `.env` donne le nom du module de `app/` à utiliser : `collecte_ssh` (vraies machines) ou `collecte_factice` (fausses données). Si Rayane préfère sa version, il dépose `app/collecte.py` et on met `STATS_COLLECTE=collecte` : rien d'autre à changer.
