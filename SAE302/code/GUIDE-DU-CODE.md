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
├── config.py         réglages (base de données, clé de session)
├── requirements.txt  liste des bibliothèques à installer
└── app/
    ├── __init__.py       crée l'appli et branche tout
    ├── models/           la base de données (les tables)
    ├── accueil/ auth/ serveurs/ montages/ stats/ utilisateurs/   les pages
    ├── collecte_factice.py   fausses données en attendant les vraies VM
    ├── templates/        les pages HTML
    └── static/           le style (CSS), le logo, le petit script du menu
```

---

## Fichiers de base

### `run.py`
Le point de départ. Il appelle `create_app()` pour fabriquer l'appli, puis la lance.
On démarre avec `python run.py`. Le `debug=True` affiche les erreurs en clair pendant le développement.

### `config.py`
Les réglages de l'appli, dans une classe `Config` :
- `SQLALCHEMY_DATABASE_URI` : **l'adresse de la base**. En production ce sera **MariaDB** (lue dans la variable d'environnement `STATS_DB_URI`) ; si cette variable n'existe pas, on tombe sur **SQLite** (un simple fichier local `stats_disque.db`), pratique pour développer. Le code Python est le même dans les deux cas.
- `SECRET_KEY` : la clé qui **signe les sessions** (le cookie de connexion). En production elle vient d'une variable d'environnement, jamais écrite en dur.

### `app/__init__.py` · fonction `create_app()`
C'est le cœur du montage. Elle :
1. crée l'objet `Flask`,
2. charge la config,
3. branche la base (`db.init_app`),
4. importe les **modèles** (pour que SQLAlchemy connaisse les tables),
5. branche tous les **blueprints** (toutes les pages),
6. crée les tables si elles n'existent pas (`db.create_all()`),
7. renvoie l'appli prête.

`db = SQLAlchemy()` est défini ici, tout en haut : c'est **l'objet base de données** que tous les modèles utilisent.

### `requirements.txt`
La liste des bibliothèques nécessaires : **Flask**, **Flask-SQLAlchemy**, **Werkzeug** (installées avec `pip install -r requirements.txt`).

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
Les comptes qui se connectent. Colonnes : `id`, `nom` (unique), `mot_de_passe` (**haché**, jamais en clair), `role_id` (**clé étrangère** vers `roles.id`).
- `liste()` : tous les utilisateurs.
- `definir_mot_de_passe(en_clair)` : transforme le mot de passe en **empreinte hachée** (via Werkzeug) et la range. On ne stocke jamais le mot de passe en clair.
- `verifie_mot_de_passe(en_clair)` : compare un mot de passe saisi avec l'empreinte stockée, renvoie vrai/faux.
- `par_nom(nom)` : cherche l'utilisateur de ce nom (ou `None`).
- `existe(nom)` : vrai si le nom est déjà pris.
- `nb_admins()` : nombre d'administrateurs (provisoire pour l'instant : il compte tous les comptes ; la vraie règle de privilège viendra avec la gestion des utilisateurs). Sert au garde-fou « on ne peut pas supprimer le dernier admin ».

### `models/serveur.py` · table `serveurs`
Une machine supervisée. Colonnes : `id`, `nom` (unique), `ip` (unique).
- `liste()` : tous les serveurs.
- `existe(nom)` : vrai si ce nom existe déjà.

### `models/montage.py` · table `montages_suivis`
Un point de montage qu'on surveille sur une machine. Colonnes : `id`, `serveur_id` (**clé étrangère** vers `serveurs.id`, en **CASCADE** : si on supprime un serveur, ses montages partent avec), `point` (ex. `/home`).
- `de_serveur(serveur_id)` : renvoie les points de montage suivis d'un serveur donné.

**Les relations entre tables** (ce que montre le schéma de la fiche récap) :
- un **utilisateur** a un **rôle** (`utilisateurs.role_id` → `roles.id`) : un rôle pour plusieurs utilisateurs (1 vers ∞).
- une **machine** a plusieurs **montages suivis** (`montages_suivis.serveur_id` → `serveurs.id`) : 1 vers ∞.
- un **rôle** porte une **somme de privilèges** (combinaison de bits, pas une vraie clé étrangère).

---

## Les pages · un dossier par domaine

Chaque dossier contient `routes.py` (les fonctions qui répondent aux adresses) et `__init__.py` (qui expose la liste `blueprints` pour que `create_app` la branche).

### `accueil/routes.py` · adresse `/`
- `index()` : compte les serveurs, les montages et les utilisateurs, puis affiche le **tableau de bord** (`accueil.html`) avec ces trois chiffres.

### `auth/routes.py` · adresse `/connexion/`
La **page de connexion** (Log In seulement, pas d'inscription : les comptes sont créés par un admin dans l'appli).
- `index()` : 
  - en **GET** (on arrive sur la page) : affiche le formulaire.
  - en **POST** (on a cliqué « Se connecter ») : récupère l'identifiant et le mot de passe, cherche l'utilisateur avec `par_nom`, vérifie le mot de passe avec `verifie_mot_de_passe`. Si c'est bon, enregistre l'identité dans la **session** et renvoie vers l'accueil. Sinon, réaffiche la page avec un message d'erreur (code **401**, « non autorisé »).

### `serveurs/routes.py`, `montages/routes.py`, `utilisateurs/routes.py`
Pages encore à construire : chaque `index()` affiche pour l'instant une page d'attente (`placeholder.html`). Ce sont mes prochaines tâches (gestion des machines, des montages, des comptes).

### `stats/routes.py` · adresse `/stats/`
La **page des statistiques disque**.
- `index()` : pour chaque machine, récupère la liste de ses points de montage suivis, puis demande les statistiques (`statistiques(...)`). Chaque résultat devient une **ligne** du tableau. Si une machine ne répond pas, l'exception `ServeurInjoignable` est attrapée et la machine s'affiche en « Injoignable » **sur sa propre ligne** (les autres machines s'affichent quand même). Enfin, envoie tout au gabarit `stats.html`.

### `app/collecte_factice.py`
En attendant les vraies machines virtuelles de Rayane, ce fichier **imite** la vraie collecte, avec les mêmes noms de fonctions, mais renvoie des **données inventées**. Quand les VM seront prêtes, on remplacera cet import par la vraie collecte (c'est ma tâche J10).
- `ServeurInjoignable` : l'erreur levée quand un serveur ne répond pas.
- `ip_valide(texte)` : vrai si le texte est une adresse IPv4 correcte.
- `ping(ip)` : dit si la machine répond (ici : toujours oui).
- `montages_disponibles(ip)` : la liste des points de montage d'une machine (ici : une liste fixe).
- `statistiques(ip, points)` : pour chaque point, renvoie le total, l'utilisé, le libre et les pourcentages. Les pourcentages sont calculés **par rapport au total** ; leur somme peut faire un peu moins de 100 % à cause des blocs réservés à root sur ext4 (point calé avec Rayane).

---

## Le visuel · `app/templates/` et `app/static/`

- `templates/base.html` : le **gabarit commun** (en-tête LINRJ, menu, pied de page). Toutes les autres pages « héritent » de lui et ne remplissent que leur contenu.
- `templates/accueil.html` : les trois gros chiffres du tableau de bord.
- `templates/connexion.html` : le formulaire de connexion.
- `templates/stats.html` : le tableau des statistiques (une ligne par montage, ligne rouge si la machine est injoignable).
- `templates/placeholder.html` : la page d'attente des parties pas encore faites.
- `static/css/despro.css` : le style du tableau de bord (thème Skynium DESPRO), par-dessus le style commun `skynium/style.css`.
- `static/js/menu.js` : le petit script qui ouvre/ferme le menu sur téléphone.

---

## Questions que le prof peut poser (et quoi répondre)

- **« C'est quoi un blueprint ? »** Un paquet de routes regroupées par domaine, qu'on branche sur l'application. Ça garde le code rangé.
- **« Pourquoi `create_app()` et pas l'appli en direct ? »** C'est le modèle « application factory » du TP3 : on fabrique l'appli dans une fonction, ce qui permet de la configurer différemment (ex. pour les tests) et évite les imports circulaires.
- **« Où sont les mots de passe ? »** Hachés en base (Werkzeug, algorithme scrypt). On ne stocke jamais le mot de passe en clair ; à la connexion on compare les empreintes.
- **« Comment marchent les droits (privilèges) ? »** Chaque privilège est une puissance de 2 (1, 2, 4). Un rôle est la **somme** des siens, et on teste avec un ET bit à bit (`&`).
- **« SQLite ou MariaDB ? »** La cible est MariaDB (choix d'équipe, vu aussi en R310). Je développe le web en SQLite car le code SQLAlchemy est identique : seule l'adresse de la base change dans `config.py`.
- **« Et les vraies données des serveurs ? »** Pour l'instant une collecte factice me permet d'avancer le web. Rayane prépare la vraie collecte par SSH ; je la brancherai à la place sans changer le reste.
