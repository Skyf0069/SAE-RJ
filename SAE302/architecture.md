# 🏗️ Architecture

> **25/12/2026** : l'application est écrite. Ce document garde la conception de départ ; l'état réel est dans [code/GUIDE-DU-CODE.md](code/GUIDE-DU-CODE.md) et [guides/](guides/). Base retenue : MariaDB.

> Mise à jour du 04/12/2026 : on part **exactement de la structure du TP3 de R309** (version `app_produits/`, voir [sources/TP3_R309/](sources/TP3_R309/)). Le code ira par défaut dans un dossier `code/` (à créer) de ce dossier de SAÉ (à confirmer par Jonathan et Rayane).

## Vue d'ensemble

```
 Navigateur ──HTTP──► Application Flask (serveur d'application)
                         ├─ Blueprints : auth · stats · serveurs · montages · utilisateurs
                         ├─ Base SQLite ou MariaDB (question Q27) via SQLAlchemy
                         └─ Module de collecte ──SSH (clé)──► Serveur 1, Serveur 2, Serveur 3 …
                                                              lit les montages et lance « df -k »
```

## Ce que le TP3 de R309 nous impose (analyse du code fourni)

Le dossier `sources/TP3_R309/` contient trois versions :

| Version | Ce qu'elle montre | Pour nous |
|---|---|---|
| `produits/` | Tout dans un seul `app.py` : `Flask`, `SQLAlchemy(app)`, modèle `Produit`, routes, `db.create_all()` dans `main()` | Version de départ du TP, pas à copier |
| `user_app/` | `create_app()` dans `app/__init__.py`, `app/routes/__init__.py` qui donne une liste `blueprints`, un blueprint `user_bp` | Montre le principe de la liste `blueprints` |
| `app_produits/` | **Version de référence** : `config.py` (classe `Config`), `run.py`, `app/__init__.py` avec `db = SQLAlchemy()` et `create_app(config_class=Config)`, un dossier par module (`app/produits/`) avec `routes.py` et une liste `blueprints`, modèles dans `app/models/`, gabarits dans `app/templates/` | **C'est cette structure qu'on reprend** |

Les règles de `app_produits/` que l'on garde telles quelles :

1. **`config.py` à la racine** avec une classe `Config` : `SQLALCHEMY_DATABASE_URI`, `SQLALCHEMY_TRACK_MODIFICATIONS = False`, `SQLALCHEMY_ENGINE_OPTIONS`.
2. **`run.py`** : `app = create_app(Config)` puis `app.run(debug=True)` (seulement en développement).
3. **`app/__init__.py`** : `db = SQLAlchemy()` global, puis `create_app(config_class=Config)` qui fait `app.config.from_object(config_class)`, `db.init_app(app)`, et **importe les blueprints dans la fonction** (pour éviter les imports circulaires, comme le dit le commentaire du TP).
4. **Un dossier par module** (`app/produits/`) : `routes.py` crée le blueprint (`produits_bp = Blueprint('produits', __name__, template_folder='../templates')`), et `__init__.py` expose `blueprints = [produits_bp]`.
5. **Modèles dans `app/models/`**, un fichier par table, style SQLAlchemy 2 : `Mapped[...]` et `mapped_column(...)`, `__tablename__` explicite, `String(n)` avec une longueur.
6. **Méthodes statiques sur le modèle** pour toutes les opérations sur la base : `liste()`, `existe(...)`, `ajoute_...()`, `supprime_...()`, `maj_...()`. Elles supposent les données **déjà validées** : la validation se fait dans la route (`request.form.get(...).strip()`, contrôles, puis appel du modèle), puis `redirect(url_for('module.vue'))`.
7. **Gabarits dans `app/templates/`**, liens avec `url_for('blueprint.fonction')`.

Ce que le TP3 n'a pas et qu'il nous faut en plus (sans changer la structure) :

| Manque dans le TP3 | Ce qu'on ajoute | Où |
|---|---|---|
| Pas de session | `SECRET_KEY` dans `Config` (lue dans une variable d'environnement, jamais écrite dans le code) | `config.py` |
| Pas d'authentification | Blueprint `auth` (connexion, déconnexion), mots de passe hachés avec `werkzeug.security` (fourni avec Flask) ; Flask-Login seulement si le prof l'accepte (Q14) | `app/auth/` |
| Pas de droits | Décorateur `privilege_requis(n)` posé sur chaque route | `app/auth/droits.py` |
| Création des tables dans `main()` (version `produits/` seulement) | Une commande d'installation qui crée les tables, les privilèges, les rôles et le premier administrateur (tâche R5 de Rayane) | `app/installation.py` |
| Suppression par un simple lien GET (`/delete/<reference>`) | Suppression par un formulaire POST, avec confirmation (G5) : un lien GET peut être déclenché sans le vouloir | routes de chaque module |
| Mot de passe de la base écrit en clair dans `config.py` (`qamu:qamu`) | Adresse de la base lue dans une variable d'environnement, avec une valeur par défaut pour le développement | `config.py` |

## Arborescence prévue (calquée sur `app_produits/`)

```
code/
├── config.py                   classe Config (base, SECRET_KEY, réglages SSH)
├── run.py                      app = create_app(Config)
├── requirements.txt            (Rayane, R6)
└── app/
    ├── __init__.py             db = SQLAlchemy() ; create_app() enregistre les blueprints de chaque module
    ├── models/
    │   ├── privilege.py        Privilege
    │   ├── role.py             Role
    │   ├── utilisateur.py      Utilisateur
    │   ├── serveur.py          Serveur
    │   └── montage_suivi.py    MontageSuivi
    ├── auth/         __init__.py (blueprints = [auth_bp])         routes.py · droits.py
    ├── stats/        __init__.py (blueprints = [stats_bp])        routes.py
    ├── serveurs/     __init__.py (blueprints = [serveurs_bp])     routes.py
    ├── montages/     __init__.py (blueprints = [montages_bp])     routes.py
    ├── utilisateurs/ __init__.py (blueprints = [utilisateurs_bp]) routes.py
    ├── collecte.py             fonctions de collecte (Rayane), pas un blueprint
    ├── collecte_factice.py     fausses données pour avancer sans les serveurs (C1)
    ├── installation.py         création des tables et du premier admin (Rayane, R5)
    └── templates/              base.html (menu commun) + une page par vue
```

Dans `create_app`, la seule différence avec le TP3 est qu'on a cinq modules au lieu d'un :

```python
    from app.auth import blueprints as bp_auth
    from app.stats import blueprints as bp_stats
    from app.serveurs import blueprints as bp_serveurs
    from app.montages import blueprints as bp_montages
    from app.utilisateurs import blueprints as bp_utilisateurs
    for blueprint in bp_auth + bp_stats + bp_serveurs + bp_montages + bp_utilisateurs:
        app.register_blueprint(blueprint)
```

## Modèle de données (style du TP3)

| Classe (`__tablename__`) | Champs (`mapped_column`) | Méthodes statiques prévues |
|---|---|---|
| `Privilege` (`privileges`) | id (1, 2, 4), nom `String(50)` | `liste()` |
| `Role` (`roles`) | id (1, 2, 3), nom `String(30)`, privileges (1, 3, 7) | `liste()`, `a_privilege(role_id, n)` |
| `Utilisateur` (`utilisateurs`) | id, nom `String(30)` unique, mot_de_passe `String(255)` (haché), role_id (clé étrangère) | `liste()`, `existe(nom)`, `ajoute_utilisateur(...)`, `supprime_utilisateur(id)`, `maj_utilisateur(...)`, `nb_admins()` |
| `Serveur` (`serveurs`) | id, nom `String(50)` unique, ip `String(45)` unique | `liste()`, `existe(nom)`, `ajoute_serveur(nom, ip)`, `supprime_serveur(id)`, `maj_ip(id, ip)` |
| `MontageSuivi` (`montages_suivis`) | id, serveur_id (clé étrangère, suppression en cascade), point `String(255)`, unique par serveur | `de_serveur(serveur_id)`, `est_suivi(serveur_id, point)`, `ajoute_montage(...)`, `supprime_montage(...)` |

- Un droit se teste par un ET bit à bit : `role.privileges & 2` pour la gestion des serveurs.
- Toutes les chaînes ont une **longueur** (`String(n)`), comme au TP3 : c'est obligatoire pour MariaDB et sans effet gênant pour SQLite. Le même code marche donc avec les deux bases.

## Base de données : **MariaDB** (décidé le 07/12/2026 ; aussi vu en R310)

Le TP3 utilise **MariaDB** (`mariadb+mariadbconnector://qamu:qamu@localhost/produits`). L'équipe avait retenu **SQLite** (Q4). On pose la question à M. Würbel le 08/12. Grâce à SQLAlchemy, **le code Python est le même** : seule l'adresse de la base dans `config.py` change. Ce qui change vraiment, c'est l'installation et le déploiement (partie de Rayane).

| | MariaDB (comme au TP3) | SQLite |
|---|---|---|
| Fidélité au TP3 | Identique au TP3 | Écart à justifier (le sujet impose SQLAlchemy et les blueprints, pas le moteur de base) |
| Ce qu'il faut installer | Un serveur MariaDB, une base et un utilisateur dédiés ; le paquet Python `mariadb`, qui demande en général la bibliothèque MariaDB Connector/C du système (paquet `libmariadb-dev` sur Debian) | Rien : SQLite est inclus dans Python |
| « Installable sur une machine quelconque » | Le script d'installation doit installer et configurer MariaDB (ou exiger un serveur existant), et gérer un mot de passe de base de plus | Le script crée seulement un fichier ; aucun service en plus |
| Configuration | Adresse, utilisateur et mot de passe de la base dans la configuration | Chemin du fichier dans la configuration |
| Sauvegarde | `mariadb-dump` | Copie du fichier |
| Plusieurs utilisateurs en même temps | Fait pour ça | Suffisant pour quelques administrateurs (écritures rares) |
| Sur les VM QamU | D'après `config.py` du TP3, l'utilisateur `qamu` de MariaDB existait déjà en TP | Rien à préparer |

**Ce qu'on fait en attendant la réponse** : on code avec SQLite en développement (rien à installer), en écrivant les modèles comme au TP3 (`String(n)` partout). Si le prof veut MariaDB, on change l'adresse dans `config.py` et Rayane adapte le script d'installation (R5, R6).

## Collecte par SSH, comme au TP5 de R202

1. Sur chaque serveur suivi, un **compte dédié non privilégié** (ex. `diskstat`), sans mot de passe utilisable.
2. Une **paire de clés dédiée**, sans phrase de passe (connexion automatique), générée sur le serveur d'application ; la clé publique dans `~diskstat/.ssh/authorized_keys`, droits `700` sur `.ssh` et `600` sur le fichier.
3. Une **commande forcée** dans `authorized_keys` (`command="/home/diskstat/bin/filtre.sh",no-port-forwarding,no-pty,…`) : un script qui, comme celui du TP5 avec `$SSH_ORIGINAL_COMMAND`, **n'autorise que deux commandes** (`cat /etc/fstab` et `df -k …`) et refuse tout le reste, y compris `;`, `|` et `&`.
4. L'application lit `/etc/fstab` (le sujet indique que les partitions y sont), garde **ext2, ext3, ext4, vfat**, et lit les blocs de 1 Ko avec `df -k`.

Ainsi, même si la clé était volée, elle ne permettrait que de lire l'occupation des disques.

**Architecture de test sur QamU** : 1 machine virtuelle pour l'application et 2 ou 3 machines virtuelles « serveurs », avec plusieurs partitions de types différents (ext4, ext3, vfat…) déclarées dans `/etc/fstab`.

## Interface entre les deux parties (à figer en premier, C1)

Pour que Jonathan (pages) et Rayane (collecte) avancent en parallèle, on fixe ces fonctions dès le début ; Jonathan travaille avec `collecte_factice.py`, qui a les mêmes fonctions et renvoie des données d'exemple.

```python
# app/collecte.py (Rayane)
def ip_valide(texte: str) -> bool
def ping(ip: str) -> bool
def montages_disponibles(ip: str) -> list[dict]   # [{"point": "/home", "fs": "ext4", "device": "/dev/sdb1"}]
def statistiques(ip: str, points: list[str]) -> list[dict]
    # [{"point": "/home", "total": 10255636, "utilises": 1234567, "pct_utilises": 12.0,
    #   "libres": 9021069, "pct_libres": 88.0}]
# Erreur commune : ServeurInjoignable (le serveur ne répond pas en SSH)
```

## Sécurité

- Mots de passe hachés (`werkzeug.security`), clé secrète de session et mot de passe de la base dans des variables d'environnement, jamais dans le code.
- Un décorateur `@privilege_requis(n)` sur **chaque route**, en plus du menu grisé.
- Suppressions par formulaire POST, jamais par un simple lien.
- Formulaires protégés contre le CSRF (Flask-WTF, si Q14 le permet ; sinon jeton fait à la main, en bonus).
- Requêtes uniquement par l'ORM (pas d'injection SQL).
- Côté serveurs suivis : compte dédié, clé dédiée, commande forcée (voir plus haut).
- Tous les garde-fous : voir la partie 8 du cahier des charges (ceux de la version minimum et ceux en bonus : [plan-jonathan.md](plan-jonathan.md)).
