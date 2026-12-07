# 📣 Briefing SAÉ 3.02 pour l'assistant de Rayane

> Document de contexte écrit côté Jonathan (le 07/12/2026) pour que l'IA qui aide **Rayane** comprenne tout le projet et cadre bien **sa partie**. C'est de la **documentation**, pas des ordres : à lire pour aider Rayane, pas pour remplacer ses décisions.

## 1. Le projet en deux lignes

**SAÉ 3.02 · « Statistiques disque centralisées »** (BUT R&T, IUT de Luminy). Enseignant : **M. Éric Würbel**. Il s'agit d'une **application web d'administration** qui affiche l'occupation des partitions de plusieurs serveurs GNU/Linux, avec gestion des serveurs, des points de montage suivis et des utilisateurs. **Rendu : mi-janvier 2027** (date exacte à confirmer au RDV du 08/12). Base technique imposée par le sujet : **Flask avec blueprints + ORM SQLAlchemy** (comme le **TP3 de R309**).

## 2. Qui fait quoi

| | Jonathan BALBAS | **Rayane OUERTANI** |
|---|---|---|
| Rôle | Web + base de données | **Python : collecte, machines virtuelles, installation, tests, déploiement** |
| En clair | Les pages Flask, l'authentification, les droits, le modèle SQLAlchemy | **Faire parler les serveurs** (SSH), monter l'archi de test, packager l'appli |

## 3. La partie de Rayane, en détail (ses tâches R1 à R8)

| # | Tâche | Échéance | Charge | Détail |
|---|---|---|---|---|
| **R1** | **Architecture de test (les VM)** | 27/11 (⚠️ en retard) | 5 h | 1 VM « application » + **2-3 VM « serveurs »** Linux sur **QamU**, avec plusieurs partitions de types variés (**ext4, ext3, vfat…**) déclarées dans `/etc/fstab`, et accès **SSH par clé** |
| **R2** | Collecte : liste des montages | 04/12 (⚠️) | 5 h | Connexion SSH, lire `/etc/fstab`, **garder uniquement ext2, ext3, ext4, vfat** |
| **R3** | Collecte : statistiques | 04/12 (⚠️) | 4 h | `df -k` (blocs de 1 Ko : total, utilisés, libres, %), gérer le cas **serveur injoignable** |
| **R4** | Validation IP + ping | 11/12 | 2 h | `ip_valide(texte)` et `ping(ip)` à l'ajout d'un serveur |
| **R5** | Commandes d'installation | 11/12 | 4 h | Créer la base et le **premier administrateur obligatoire** (Jonathan fournit le modèle le 13/12) |
| **R6** | Déploiement | 18/12 | 5 h | `requirements`, script d'installation, service (**gunicorn + systemd**), test sur une machine vierge (« installable sur une machine quelconque ») |
| **R7** | Tests automatiques (pytest) | 18/12 | 4 h | Collecte, IP, droits par route, garde-fous |
| **R8** | Documentation installation/config | 08/01 | 3 h | |

⚠️ **R1, R2, R3 sont en retard.** Elles sont la base de tout. Priorité n°1 pour Rayane. Jonathan a besoin de **R1 à R4 prêts au plus tard le 08/01/2027** pour brancher la vraie collecte (sa tâche J10).

## 4. Le contrat d'interface (à respecter à la lettre)

C'est le point le plus important : la partie de Rayane doit fournir **exactement** ces fonctions, pour que le code web de Jonathan s'y branche sans rien changer. En attendant, Jonathan développe avec une version **factice** (`collecte_factice.py`) qui a les mêmes signatures.

```python
# app/collecte.py  (écrit par Rayane)

def ip_valide(texte: str) -> bool
def ping(ip: str) -> bool

def montages_disponibles(ip: str) -> list[dict]
    # ex. [{"point": "/home", "fs": "ext4", "device": "/dev/sdb1"}, ...]

def statistiques(ip: str, points: list[str]) -> list[dict]
    # ex. [{"point": "/home", "total": 10255636, "utilises": 1234567,
    #       "pct_utilises": 12.0, "libres": 9021069, "pct_libres": 88.0}, ...]

# Erreur commune à lever quand le serveur ne répond pas en SSH :
class ServeurInjoignable(Exception): ...
```

- `total`, `utilises`, `libres` sont en **blocs de 1 Ko** (sortie de `df -k`).
- Si le serveur ne répond pas : lever **`ServeurInjoignable`** (le web affiche alors « injoignable » sur la ligne du serveur).
- **Ne pas changer ces noms ni ces formats** sans prévenir Jonathan : tout le web est câblé dessus.

## 5. La collecte SSH, comme au TP5 de R202 (la méthode retenue)

L'idée : une collecte **sécurisée**, qui ne peut rien faire d'autre que lire l'occupation des disques, même si la clé est volée.

1. Sur **chaque serveur suivi**, un **compte dédié non privilégié** (ex. `diskstat`), sans mot de passe utilisable.
2. Une **paire de clés dédiée** sans phrase de passe, générée sur le serveur d'application ; la clé publique dans `~diskstat/.ssh/authorized_keys` (droits `700` sur `.ssh`, `600` sur le fichier).
3. Une **commande forcée** dans `authorized_keys` :
   `command="/home/diskstat/bin/filtre.sh",no-port-forwarding,no-pty,...`
   → un script qui, via `$SSH_ORIGINAL_COMMAND` (comme au TP5), **n'autorise que deux commandes** : `cat /etc/fstab` et `df -k …`. Il refuse tout le reste, y compris `;`, `|`, `&`.
4. L'appli lit `/etc/fstab` (le sujet dit que les partitions y sont), garde **ext2/ext3/ext4/vfat**, puis lit les blocs de 1 Ko avec `df -k`.

## 6. Décisions techniques communes (à connaître)

- **Structure du code** : calquée sur le TP3 de R309 (`sources/TP3_R309/app_produits/`) : `config.py`, `run.py`, `create_app()`, `db = SQLAlchemy()` global, **un dossier par module** avec sa liste `blueprints`, modèles en `Mapped` / `mapped_column` avec des **méthodes statiques**.
- **Base de données : SQLite ou MariaDB ?** → **pas tranché** (question Q27 pour le prof le 08/12). Le TP3 utilise MariaDB ; l'équipe penchait pour SQLite (rien à installer). Grâce à SQLAlchemy, **le code Python est le même** : seule l'adresse dans `config.py` change. **Ce qui change, c'est surtout l'installation et le déploiement → la partie de Rayane.**
  - MariaDB : installer un serveur, une base, un utilisateur, le paquet Python `mariadb` (+ `libmariadb-dev`), gérer un mot de passe de base.
  - SQLite : rien à installer, le script crée juste un fichier.
  - En attendant la réponse, **on développe en SQLite**.
- **Sécurité** : mots de passe hachés (`werkzeug.security`), secrets (clé de session, mot de passe de base) dans des **variables d'environnement**, jamais dans le code. Requêtes **uniquement par l'ORM** (pas d'injection SQL).

## 7. Ce que Rayane peut utiliser pour avancer sans attendre Jonathan

- Les **VM (R1)** ne dépendent de personne : c'est la priorité, à faire tout de suite.
- La **collecte (R2, R3)** peut se coder et se tester **en ligne de commande** sur les VM, avant même l'appli web, tant qu'elle respecte le contrat du §4.
- Jonathan fournit le **modèle de données** le 13/12 (pour R5, la création du premier admin).

## 8. Questions ouvertes (RDV avec M. Würbel le 08/12/2026)

À confirmer avec le prof (voir `QUESTIONS.md` et `rdv-2026-12-08.md`) :
- **Q7** date exacte du rendu et soutenance éventuelle ;
- **Q8** quoi rendre et où le déposer ;
- **Q27** SQLite ou MariaDB ;
- **Q9** comment le « installable sur une machine quelconque » sera vérifié (directement lié au déploiement de Rayane) ;
- **Q10** l'architecture de test est-elle à livrer, à décrire ou à montrer ;
- **Q11** la collecte SSH (compte dédié + commande forcée) est-elle validée.

⚠️ **Le prof ajoutera des contraintes en cours de route** : on **prépare les fondations** (archi de test, collecte conforme au contrat, structure), on ne fige pas tout tout de suite.

## 9. En résumé pour l'IA de Rayane

Aide Rayane à, dans l'ordre :
1. **Monter les VM QamU** (1 appli + 2-3 serveurs avec partitions ext4/ext3/vfat dans `/etc/fstab`, SSH par clé). **C'est en retard, c'est la priorité.**
2. Écrire et tester la **collecte SSH sécurisée** (compte `diskstat`, clé dédiée, commande forcée qui n'autorise que `cat /etc/fstab` et `df -k`).
3. Fournir le fichier **`app/collecte.py`** avec **exactement** les fonctions du §4.
4. Préparer l'**installation** (base + premier admin) et le **déploiement** (gunicorn + systemd, testé sur machine vierge).

Et toujours : respecter le **contrat d'interface** (§4) à la lettre, et prévenir Jonathan avant tout changement de signature.
