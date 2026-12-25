# 🗺️ Guide du code LINRJ (pour tout comprendre)

> But : pouvoir expliquer **chaque fichier** et **chaque fonction** si on me pose la question.
> LINRJ = l'application web de la SAÉ 3.02 (statistiques d'occupation disque de plusieurs serveurs Linux).
> Elle est écrite en **Flask** (framework web Python) avec **SQLAlchemy** (pour parler à la base de données), comme au TP3 de R309.

## Comment l'appli est organisée (vue d'ensemble)

Quand quelqu'un ouvre une page :
1. Le navigateur demande une adresse (ex. `/stats/`).
2. Flask regarde quelle **fonction** répond à cette adresse (c'est une **route**).
3. La fonction va chercher les données dans la **base** (via les **modèles**).
4. Elle remplit un **gabarit HTML** (template) avec ces données et le renvoie au navigateur.

Le code est découpé par **domaine** : un dossier par partie du site (accueil, connexion, machines, montages, stats, utilisateurs). Chaque domaine est un **blueprint** : un petit paquet de routes que l'on branche sur l'application. Ça évite d'avoir un seul gros fichier.

```
code/
├── run.py            lance l'appli
├── config.py         réglages, lus dans le fichier .env
├── .env.exemple      modèle du fichier .env (le vrai n'est jamais dans le dépôt)
├── requirements.txt  bibliothèques à installer
├── tests/            86 tests automatiques (pytest)
└── app/
    ├── __init__.py          crée l'appli et branche tout
    ├── installation.py      tables, privilèges, rôles, commande creer-admin
    ├── choix_collecte.py    choisit la vraie ou la fausse collecte
    ├── collecte_ssh.py      vraie collecte (SSH)
    ├── collecte_factice.py  fausses données, pour développer sans machines
    ├── models/              la base de données (les tables)
    ├── auth/                connexion (routes.py), droits (droits.py), blocage (blocage.py)
    ├── accueil/ serveurs/ montages/ stats/ utilisateurs/   les pages
    ├── templates/           les pages HTML
    └── static/              le style (CSS), le logo, le petit script du menu
```

**Le trajet d'une demande, du début à la fin** (à savoir raconter) : j'ouvre `/stats/resultat?serveur=1`.
1. `charger_utilisateur()` lit le cookie de session et relit mon compte en base.
2. `exiger_connexion()` : pas de session, donc direction la page de connexion ; sinon on continue.
3. `@privilege_requis(CONSULTATION)` : mon rôle contient-il le privilège 1 ? Sinon, page 403.
4. `resultat()` lit en base les machines cochées et leurs points suivis.
5. `interroger()` appelle `statistiques()`, qui lance `ssh diskstat@IP "df -k /data1"`.
6. Sur la machine, `filtre.sh` vérifie la commande, puis lance `df`.
7. `lire_df()` transforme le texte en nombres, et `stats.html` en fait un tableau.

---

## Fichiers de base

### `run.py`
Le point de départ. Il appelle `create_app()`. En développement : `python run.py` (avec `STATS_DEBUG=1`, les erreurs s'affichent en clair). En production, c'est **gunicorn** qui le charge (`run:app`), car le petit serveur de Flask n'est pas fait pour ça.

### `config.py`
Les réglages, dans une classe `Config`. Chaque réglage est lu dans une variable d'environnement ; `load_dotenv()` les prend dans le fichier `.env`. Comme ça, **aucun mot de passe n'est écrit dans le code**.
- `SQLALCHEMY_DATABASE_URI` : l'adresse de la base. **MariaDB** en production, **SQLite** (un simple fichier) si rien n'est réglé.
- `SECRET_KEY` : la clé qui **signe les sessions**. Sans elle, n'importe qui pourrait fabriquer un cookie « je suis admin ».
- `PERMANENT_SESSION_LIFETIME` : déconnexion après 30 minutes sans activité.
- `COLLECTE`, `SSH_...` : quelle collecte utiliser, avec quel compte et quelle clé.

### `app/__init__.py` · fonction `create_app()`
Le montage : crée l'objet `Flask`, charge la config, branche la base, les **blueprints** (les pages), les contrôles d'accès (`droits.brancher`), prépare la base (`initialiser_base`), puis renvoie l'appli. Elle contient aussi :
- `milliers()` : écrit 20511272 sous la forme 20 511 272.
- `page_erreur()` : une page claire pour les erreurs 400, 403, 404 et 500.
- `entetes_securite()` : interdit d'afficher l'appli dans une autre page et de charger des scripts venus d'ailleurs.

### `app/installation.py`
- `initialiser_base()` : crée **ce qui manque** (tables, 3 privilèges, 3 rôles du sujet). Elle peut être relancée : elle n'efface rien.
- `creer-admin` : commande `flask --app run creer-admin`. Elle demande un mot de passe et crée un administrateur. C'est le seul moyen d'avoir le tout premier compte.
- `etat` : commande qui résume la base (nombre de machines, de comptes…).

---

## La base de données · dossier `app/models/`

Un **modèle** = une **table** de la base, décrite sous forme de classe Python. Chaque attribut `Mapped[...] = mapped_column(...)` est une **colonne**.

### `models/__init__.py`
Importe les 5 modèles pour qu'ils soient tous connus de SQLAlchemy quand on crée les tables.

### `models/privilege.py` · table `privileges`
Les droits de base. Colonnes : `id` (1, 2, 4) et `nom`.
- `liste()` : renvoie tous les privilèges.

### `models/role.py` · table `roles`
Un rôle regroupe plusieurs privilèges sous forme d'une **somme de bits**.
Colonnes : `id`, `nom`, `privileges` (un entier, ex. 7 = 1+2+4).
- `liste()` : renvoie tous les rôles.
- `a_privilege(role_id, n)` : dit si un rôle possède le privilège `n`. On compare **bit à bit** avec `&` (ET logique). Exemple : un rôle à 7 (= 1+2+4) possède le privilège 2, car `7 & 2` vaut 2 (vrai).

### `models/utilisateur.py` · table `utilisateurs`
Les comptes. Colonnes : `id`, `identifiant` (pour se connecter, unique), `nom` (affiché), `mot_de_passe` (**haché**), `role_id` (**clé étrangère** vers `roles.id`).
- `liste()`, `par_identifiant()`, `existe()` : recherches.
- `ajoute(...)`, `supprime()` : écritures.
- `probleme_mot_de_passe()` : renvoie la raison du refus (moins de 8 caractères), ou `None`.
- `definir_mot_de_passe()` / `verifie_mot_de_passe()` : hachage avec Werkzeug (scrypt). On compare des empreintes, on ne garde jamais le mot de passe.
- `est_admin()` : le rôle contient-il le privilège 4 ?
- `nb_admins()`, `est_dernier_admin()` : servent au garde-fou « jamais 0 administrateur ».

### `models/serveur.py` · table `serveurs`
Une machine suivie. Colonnes : `id`, `nom` (unique), `ip` (unique).
- `liste()`, `existe(nom)`, `par_ip(ip)` : recherches.
- `ajoute()`, `change_ip()`, `supprime()` : écritures. `supprime()` retire aussi les points suivis.

### `models/montage.py` · table `montages_suivis`
Un point de montage suivi. Colonnes : `id`, `serveur_id` (**clé étrangère**, en **CASCADE**), `point`. Le couple (`serveur_id`, `point`) est **unique** : la base refuse elle-même un doublon.
- `de_serveur()`, `ajoute()`, `retire()`.

```mermaid
erDiagram
    ROLES ||--o{ UTILISATEURS : "role_id"
    SERVEURS ||--o{ MONTAGES_SUIVIS : "serveur_id (CASCADE)"
    PRIVILEGES }o..o{ ROLES : "somme de bits"
    PRIVILEGES { int id PK "1, 2 ou 4" string nom }
    ROLES { int id PK string nom int privileges "1, 3 ou 7" }
    UTILISATEURS { int id PK string identifiant UK string nom string mot_de_passe "haché" int role_id FK }
    SERVEURS { int id PK string nom UK string ip UK }
    MONTAGES_SUIVIS { int id PK int serveur_id FK string point }
```

**Les relations entre tables** (ce que montre le schéma de la fiche récap) :
- un **utilisateur** a un **rôle** (`utilisateurs.role_id` → `roles.id`) : un rôle pour plusieurs utilisateurs (1 vers ∞).
- une **machine** a plusieurs **montages suivis** (`montages_suivis.serveur_id` → `serveurs.id`) : 1 vers ∞.
- un **rôle** porte une **somme de privilèges** (combinaison de bits, pas une vraie clé étrangère).

---

## Les pages · un dossier par domaine

Chaque dossier contient `routes.py` (les fonctions qui répondent aux adresses) et `__init__.py` (qui expose la liste `blueprints` pour que `create_app` la branche).

### `auth/droits.py` · le contrôle des accès (à bien connaître)
- `CONSULTATION = 1`, `GESTION = 2`, `ADMINISTRATION = 4` : les privilèges du sujet.
- `a_droit(privilege)` : test bit à bit. Un gestionnaire a 3 : `3 & 2` vaut 2 (oui), `3 & 4` vaut 0 (non).
- `@privilege_requis(privilege)` : **décorateur** posé au-dessus de chaque route. Il s'exécute avant la page et renvoie 403 si le droit manque. Griser le menu ne suffit pas : on peut taper l'adresse à la main.
- `charger_utilisateur()` : relit le compte **en base à chaque page**. Un droit retiré l'est donc tout de suite.
- `exiger_connexion()` : sans session, tout renvoie vers la connexion.
- `jeton_formulaire()` et `verifier_jeton()` : protection **CSRF**. Chaque formulaire contient un jeton secret ; un autre site ne le connaît pas et ne peut donc pas envoyer de formulaire à ma place.

### `auth/blocage.py`
Compte les échecs de connexion. Après 5 échecs en 5 minutes, l'identifiant est bloqué depuis cette adresse. Gardé en mémoire : c'est pour ça que gunicorn n'a qu'un seul processus.

### `auth/routes.py` · `/connexion/`
- `index()` : en **GET**, le formulaire ; en **POST**, vérification puis ouverture de la session. Le message est le même pour un mauvais identifiant ou un mauvais mot de passe : on ne dit pas quels comptes existent.
- `deconnexion()` : vide la session.

### `accueil/routes.py` · `/`
Message de bienvenue, rôle, nombre de machines et de points suivis.

### `serveurs/routes.py` · `/serveurs/` (privilège 2)
- `lire_ip()` : vérifie l'IP et retire les zéros en trop (`205.110.05.117` devient `205.110.5.117`). Sinon, `010` peut être lu en octal, donc comme 8.
- `ajouter()` : contrôle nom, IP et doublons, puis enregistre. `verifier_reponse()` avertit si la machine ne répond pas, **sans bloquer** (le sujet ne le demande pas).
- `modifier()` : seule l'IP change. `supprimer()` : GET demande confirmation, POST supprime.

### `montages/routes.py` · `/montages/` (privilège 2)
- `index()` : choix de la machine. `machine()` : les deux listes de la maquette.
- `ajouter()` et `supprimer()` : **silencieux**, comme le demande le sujet. `ajouter()` vérifie que le point existe vraiment sur la machine.

### `stats/routes.py` · `/stats/` (privilège 1)
- `index()` : cases à cocher. `resultat()` : le tableau.
- `interroger()` : demande une machine et note ce qui n'a pas marché (injoignable, partition non montée). Les machines sont interrogées **en même temps** (`ThreadPoolExecutor`) : une machine éteinte ne fait pas attendre les autres.

### `utilisateurs/routes.py` · `/utilisateurs/` (privilège 4)
Liste, ajout, modification, suppression. Trois garde-fous : jamais 0 administrateur, pas de suppression de son propre compte, pas de retrait de ses propres droits.

### `choix_collecte.py`, `collecte_ssh.py`, `collecte_factice.py`
Les deux collectes ont **les mêmes fonctions** (le contrat). `collecte()` renvoie celle choisie par `STATS_COLLECTE` : les pages ne savent pas laquelle tourne.

Dans `collecte_ssh.py` :
- `_ssh(ip, commande)` : lance la commande `ssh` du système. La commande est donnée **sous forme de liste**, sans passer par un shell : pas d'injection possible.
- `lire_fstab(texte)` : garde les partitions ext2, ext3, ext4 et vfat.
- `lire_df(texte, points)` : lit les blocs. Si une partition n'est pas montée, `df` répond pour le dossier parent : on le voit car la dernière colonne ne correspond pas, et on ignore la ligne.
- `ServeurInjoignable` : l'erreur levée quand la machine ne répond pas.

---

## Le visuel · `app/templates/` et `app/static/`

- `templates/base.html` : le **gabarit commun** (en-tête LINRJ, menu, pied de page). Toutes les autres pages « héritent » de lui et ne remplissent que leur contenu.
- Une page par vue : `connexion`, `accueil`, `serveurs`, `serveur_modifier`, `montages_choix`, `montages`, `stats_choix`, `stats`, `utilisateurs`, `utilisateur_modifier`.
- `confirmer.html` : la question avant une suppression. `erreur.html` : les pages d'erreur.
- `static/css/despro.css` : le style du tableau de bord (thème Skynium DESPRO), par-dessus le style commun `skynium/style.css`.
- `static/js/menu.js` : le petit script qui ouvre/ferme le menu sur téléphone.

---

## Questions que le prof peut poser (et quoi répondre)

- **« C'est quoi un blueprint ? »** Un paquet de routes regroupées par domaine, qu'on branche sur l'application. Ça garde le code rangé.
- **« Pourquoi `create_app()` et pas l'appli en direct ? »** C'est le modèle « application factory » du TP3 : on fabrique l'appli dans une fonction, ce qui permet de la configurer différemment (ex. pour les tests) et évite les imports circulaires.
- **« Où sont les mots de passe ? »** Hachés en base (Werkzeug, algorithme scrypt). On ne stocke jamais le mot de passe en clair ; à la connexion on compare les empreintes.
- **« Comment marchent les droits (privilèges) ? »** Chaque privilège est une puissance de 2 (1, 2, 4). Un rôle est la **somme** des siens, et on teste avec un ET bit à bit (`&`).
- **« SQLite ou MariaDB ? »** La cible est MariaDB (choix d'équipe, vu aussi en R310). Je développe le web en SQLite car le code SQLAlchemy est identique : seule l'adresse de la base change dans `config.py`.
- **« Comment récupérez-vous les données ? »** Par SSH, avec une clé et un compte dédié (`diskstat`). Dans `authorized_keys`, une **commande forcée** (`filtre.sh`) n'accepte que `cat /etc/fstab` et `df -k`, comme au TP5 de R202. Même volée, la clé ne sert à rien d'autre.
- **« Pourquoi pas Paramiko ? »** La commande `ssh` est déjà sur toutes les machines, et on l'a vue en cours. Une bibliothèque de moins à installer.
- **« Pourquoi utilisés + libres ne fait pas 100 % ? »** ext4 réserve environ 5 % des blocs à root. `df` les retire de la colonne « libres ».
- **« Et si une machine est éteinte ? »** Elle s'affiche « Injoignable » sur sa ligne après 5 secondes, les autres s'affichent normalement.
- **« Comment avez-vous testé ? »** 86 tests automatiques, et une installation complète sur une Debian 12 vierge avec deux machines suivies.
