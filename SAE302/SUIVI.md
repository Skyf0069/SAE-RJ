# 📋 Suivi SAÉ 3.02 · LINRJ

## 25/12/2026

- **[J]** **Application complète**, écrite avec mon IA pendant la nuit du 24 au 25 ; je dois encore tout relire.
- **[J]** **J3, J4** · Droits vérifiés sur chaque page (`auth/droits.py`, décorateur `privilege_requis`), page 403, menu grisé selon le rôle, message de bienvenue, page claire pour chaque erreur.
- **[J]** **J8** · Statistiques : choix d'une ou plusieurs machines, blocs et pourcentages, machine injoignable ou partition non montée signalées sur leur ligne. Machines interrogées en même temps.
- **[J]** **J6, J7 repris** pour suivre le sujet : page à part pour modifier l'IP, deux listes avec `< Ajouter` et `Supprimer` pour les montages.
- **[J]** **J11 (bonus)** · Confirmation avant suppression, pas d'auto-suppression ni d'auto-rétrogradation, mot de passe de 8 caractères au moins, jeton CSRF, blocage après 5 échecs, session de 30 minutes, avertissement si une machine ne répond pas.
- **[J]** **J10** · Vraie collecte par SSH (`collecte_ssh.py`), choisie avec `STATS_COLLECTE`. Version de travail : Rayane décide s'il la garde (Q6 dans `QUESTIONS-EQUIPE.md`).
- **[J]** **Installation** · `installer.sh` (base, clé SSH, premier admin, service systemd), `desinstaller.sh`, `autoriser-collecte.sh`. Version de travail aussi.
- **[J]** **Tests** · 86 tests automatiques, tous bons. Puis essai réel sur une maquette Docker : Debian 12 vierge pour l'application, 2 machines préparées avec les scripts de Rayane. Installation en 20 s, relance sans perte, désinstallation propre.
- **[J]** **J9** · Guide d'installation et guide d'utilisation (Markdown et PDF) dans `guides/`. `GUIDE-DU-CODE.md` refait.
- **[J]** Site de M. Würbel : **impossible à relire**. L'université limite l'accès à ses applications internes du 18/12 au 04/01 (menace de cybersécurité). À refaire le **4 janvier**. J'ai travaillé avec la copie du sujet déjà dans le dépôt.
- **[J]** Dépôt `EscapeGame-RPi/epreuve1-robot/` : base de l'épreuve 1 de l'Escape Game pour Rayane (hors SAÉ 3.02, sans les vrais codes).

### ⚠ Problème (J, 25/12) · Le champ « identifiant » du sujet n'est pas ce que je croyais
- **Problème** : le 16/12, j'ai ajouté un `identifiant` texte « comme le demande le sujet ». En relisant, l'identifiant du sujet est un **entier** : c'est notre colonne `id`.
- **Solution** : le champ texte est gardé pour se connecter, mais c'est un **ajout**, noté comme tel (choix C1 dans `QUESTIONS.md`).

### ⚠ Problème (J, 25/12) · Une base créée avant le 16/12 ne marche plus
- **Problème** : la colonne `identifiant` n'existe pas dans une ancienne base (dont celle de `appli-linrj`). `create_all()` crée les tables manquantes, mais ne change pas une table existante.
- **Solution** : sur la VM, la base ne contient que des essais. La supprimer, puis lancer `installer.sh` (guide d'installation, partie 7).

### ⚠ Problème (J, 25/12) · vfat impossible à monter sur la maquette
- **Problème** : le noyau de la machine d'essai ne connaît pas vfat (`unknown filesystem type`).
- **Solution** : aucune ici, mais cela a permis de vérifier le cas « déclarée mais non montée ». vfat monté est à revoir sur les VM.

## 16/12/2026

- **[J]** **Réponses du prof reçues** (mail). Rendu = code + scripts + guide d'install + guide d'utilisation ; forme installable libre ; architecture de test juste à montrer ; prérequis manuels acceptés ; collecte SSH validée, **à la demande** (pas de fréquence, pas d'historique). **Réseau : utiliser `réseau-qamu`** (réseau QamU prévu pour faire communiquer les VM) → plus besoin de Tailscale/NAT. Consigné dans `QUESTIONS.md` et note à Rayane dans `QUESTIONS-EQUIPE.md`. Reste ouvert : date exacte du rendu + soutenance (Q7).

## 16/12/2026

- **[J]** Relecture du site du prof : privilèges/rôles confirmés (1 consultation, 2 gestion, 4 admin ; rôles 1/2/3), SGBD libre, collecte SSH (subprocess/paramiko), bibliothèques suggérées (flask-login, bcrypt). Mail de questions révisé en conséquence.
- **[J]** Code : ajout du champ **`identifiant`** (login, unique) **distinct du `nom`** (nom affiché), comme le demande le sujet. Connexion par identifiant, gestion des comptes avec les deux champs, garde-fou du dernier admin conservé. Tout testé.

> Journal chronologique de nos actions, côté **Jonathan (J)** et **Rayane (R)**. On note **chaque action, même petite**, avec la date. Dès qu'il y a un **problème**, on l'écrit ici : le problème **et** la solution qui l'a réglé. Les entrées récentes en haut.

## 08/12/2026

- **[J]** **Fin de session** : rapport n°2 généré (PDF thème AMeTICE) dans `rapports/`, et **mail de questions** pour le prof préparé (`mail-questions-prof-2026-12-08.md`). Le prof a **validé notre avancement**, il veut les questions par mail.
- **[J]** Garde-fou « dernier admin » **renforcé** : le nombre d'administrateurs ne peut jamais tomber à 0, aussi bien en **supprimant** qu'en **changeant le rôle** du dernier admin (message clair). Testé.
- **[R]** ✅ **R1 terminé (architecture de test)** : `serveur2-sae302` préparé avec `preparer-serveur.sh` (1er essai réussi) : `/data1` ext4 + `/data2` **ext3**, `diskstat`, `filtre.sh`, clé verrouillée. Tests **depuis `serveur1` par le réseau** : `cat /etc/fstab` et `df -k /data1 /data2` passent ; `ls`, `df -k /; id` et la connexion sans commande sont refusés. Les 2 machines couvrent **ext4, ext3 et vfat**.
- **[R]** Rapport de session n° 2 (côté R) : `rapports/rapport-session-2026-12-08_09h51-R.pdf`.
- **[R]** Script téléchargé sur `serveur2` depuis le dépôt GitHub (public) avec `wget`, puis lu avant de le lancer en root.

- **[J]** **J5 fait** · page **Utilisateurs** : liste, ajout (nom unique + mot de passe haché + rôle), modification (rôle et mot de passe), suppression avec **garde-fou du dernier administrateur**. Hypothèse : privilège 4 = administration (à confirmer avec le prof). Testé, garde-fou compris.
- **[J]** **J7 fait** · page **Points de montage** : choix d'une machine, liste des points **suivis** (retrait) et **disponibles** (ajout), ajout/retrait silencieux et sans doublon. Testé.
- **[J]** **J6 fait** · pages **Machines** : liste, **ajout** (vérif nom + IP, refus si IP invalide / nom ou IP en double), **modification de l'IP**, **suppression** (avec cascade des montages suivis). Messages de succès / erreur ajoutés dans le gabarit commun (flash). Tout testé.
- **[J]** **J2 terminé** · ajout de la **déconnexion** (`/connexion/deconnexion`) et de la **protection des pages** : sans session, toute page redirige vers la connexion (`before_request`) ; la page de connexion reste accessible. En-tête : lien « Déconnexion (nom) » quand on est connecté. Parcours testé de bout en bout.
- **[J]** Ajout de la **question réseau (Q28)** dans la fiche de RDV : faire communiquer les deux réseaux isolés (même plage `192.168.122.0/24` des deux côtés), options A (bridge) / B (routage) / C (NAT-redirection) / D (VPN) à cocher selon la réponse du prof.
- **[J]** **VM application déployée** : `appli-linrj` (`192.168.122.134`, Debian 12 Minimal DOSI). MariaDB installé, base `linrj` + utilisateur créés. Code transféré par **SCP** (archive propre, pas de Git sur la VM). Appli lancée **sur MariaDB** : les 5 tables créées dans MariaDB. Page accessible dans le navigateur (`0.0.0.0:5000`), **connexion testée** avec un compte admin de test. Compte admin de la VM : `adminlinrj` (cohérent avec Rayane).
- **[J]** Code nettoyé : commentaires de remplissage et renvois internes (TP3, tâches, « squelette ») retirés, **un petit commentaire simple sur chaque fonction**. Ajout de `GUIDE-DU-CODE.md` (chaque fichier et chaque fonction expliqués, + questions probables du prof). Appli re-testée : toutes les pages répondent.

### ⚠ Problème (R, 08/12) · Les IP des VM changent d'un jour à l'autre
- **Problème** : les VM reçoivent leur IP par DHCP (réseau QamU) ; après redémarrage, `serveur1` est passé de `.100` à `.101` et `serveur2` a pris `.100`. LINRJ enregistre les machines par IP : une IP qui change casse la collecte.
- **Solution (provisoire)** : vérifier l'IP avec `ip -br a` à chaque séance. IP fixes à mettre en place **après la réponse du prof à Q28** (liaison des réseaux de Jonathan et Rayane), pour ne pas refaire le réseau deux fois.

### ⚠ Problème (R, 08/12) · `wget` enregistre le script sous `preparer-serveur.sh.1`
- **Problème** : un fichier du même nom existait déjà ; `wget` n'écrase pas et ajoute `.1`, donc `less` ouvrait l'ancienne version.
- **Solution** : `mv -f preparer-serveur.sh.1 preparer-serveur.sh`.

## 07/12/2026

- **[J]** Vérifié que la **base fonctionne** à l'instant T : l'appli démarre, crée les 5 tables (privileges, roles, serveurs, utilisateurs, montages_suivis), lecture **et** écriture OK (test en SQLite local, cible MariaDB identique).
- **[J]** **J2 commencé · page de connexion (Log In seulement, pas d'inscription)** : les comptes sont créés par un admin dans l'appli (J5), pas d'auto-inscription publique. Ajout au modèle `Utilisateur` de `definir_mot_de_passe` / `verifie_mot_de_passe` (hachage **scrypt** via Werkzeug) et `par_nom`. Route `auth` : GET affiche le formulaire, POST vérifie et ouvre la session (sinon 401). Page `connexion.html` au thème DESPRO + petit style de formulaire. Testé : GET 200, mauvais mot de passe 401, bon mot de passe → redirection 302 vers l'accueil.
- **[J]** Fiche récap : section 3 refaite en **schéma relationnel façon Access** (SVG) · boîtes reliées sur la bonne ligne, clé dorée sur les PK, badge FK, cardinalités **1**/**∞** (roles→utilisateurs, serveurs→montages_suivis) et trait doré pointillé « somme de bits » entre privileges et roles. PDF régénéré.
- **[J]** Fiche récap pour le RDV du 08/12 (PDF thème AMeTICE) : parcours de présentation, questions, schéma de la base (PK/FK), arborescence, timeline → `SAE302/fiche-recap-rdv-2026-12-08.pdf`.
- **[J]** Système de **rapport de session** mis en place (modèle + thème AMeTICE dans `rapports/`), premier rapport généré en PDF. Règle ajoutée pour les deux côtés.
- **[J]** Réponse à Q5 de Rayane : (1) IP à zéro devant → question pour le prof + accepter en normalisant en attendant ; (2) calcul des pourcentages → d'accord, collecte factice alignée ; (3) corrigé la page Statistiques (`try` par machine, ligne « Injoignable »).

## 07/12/2026

- **[R]** VM `serveur1--sae302` (Debian 13, `192.168.122.100`), 1er serveur suivi et VM application pour l'instant : `dosfstools` installé, `/etc/fstab` sauvegardé (`/etc/fstab.bak`).
- **[R]** Partitions de test en fichiers images montés en boucle : `/srv/d1.img` → `/data1` (ext4, 200 Mo) et `/srv/d2.img` → `/data2` (vfat, 100 Mo), déclarées dans `/etc/fstab` (`loop,nofail`), remplies à environ 30 % et 21 %.
- **[R]** Compte dédié `diskstat` créé (sans mot de passe, pas de sudo). Clé dédiée ed25519 `~/.ssh/diskstat_key` (sans phrase de passe) générée sur `adminlinrj`, clé publique posée dans `~diskstat/.ssh/authorized_keys` (700 / 600).
- **[R]** Constat pour R3 : `df -k` calcule `Uti%` = utilisés ÷ (utilisés + disponibles), arrondi au-dessus, et sur ext4 utilisés + disponibles ≠ total (5 % réservés à root). Ex. `/data1` : `df` affiche 30 %, utilisés ÷ total = 27,5 %. À trancher avec Jonathan (calcul des pourcentages du contrat).
- **[R]** Test de connexion réussi : `ssh -i ~/.ssh/diskstat_key diskstat@localhost 'cat /etc/fstab'` lit le fstab **sans mot de passe**.
- **[R]** VM `serveur2-sae302` créée (Debian 13, `192.168.122.102`), pas encore préparée. **Reprise demain** : télécharger `preparer-serveur.sh` (étape B), le lancer en root avec la clé publique et le type `ext3` (étape C), puis tester depuis `serveur1` (étape D).
- **[R]** Script `installation/serveur-suivi/preparer-serveur.sh` : prépare une machine suivie en une fois (partitions de test ext4 + ext3/vfat dans `/etc/fstab`, compte `diskstat`, `filtre.sh`, clé verrouillée), à lancer en root avec la clé publique de collecte. Pour `serveur2`.
- **[R]** Rapport de session n° 1 (côté R) : `rapports/rapport-session-2026-12-07_22h01-R.pdf`.
- **[R]** ✅ **`serveur1` terminé et sécurisé (R1, 1re machine)** : `filtre.sh` installé dans `/home/diskstat/bin/` (propriété root, 755), clé verrouillée dans `authorized_keys` avec `command="/home/diskstat/bin/filtre.sh",restrict`. Tests réussis : `cat /etc/fstab` et `df -k /data1 /data2` passent (sortie `df` en anglais, format `-P`) ; `ls`, `cat /etc/shadow`, `df -k /; id`, `df -k / | sh` et la connexion sans commande (terminal) sont **refusés**.
- **[R]** Script de commande forcée `installation/serveur-suivi/filtre.sh` écrit et testé hors VM : n'accepte que `cat /etc/fstab` et `df -k <points absolus>`, refuse le reste (`;`, `|`, `$( )`, `*`, retour à la ligne, autres commandes). Lance `df -kP` avec `LC_ALL=C` (sortie stable, en anglais).
- **[R]** Question Q5 posée à Jonathan (zéros dans l'IP, calcul des pourcentages, machine injoignable sur sa ligne).
- **[R]** Réponses à Q1 à Q3 de `QUESTIONS-EQUIPE.md` (contrat de collecte validé tel quel).
- **[J]** Convention de commits (`J -` / `R -`) et mise en place de ce suivi.
- **[J]** Lecture du site du prof : récupération des **maquettes de l'interface** (`sources/images-sujet/`), vocabulaire de LINRJ aligné (Machines, Montages), synthèse dans `sources/REFERENCE-SUJET.md`. Tri des questions pour le RDV (ce qui est déjà sur le site ne sera pas demandé).
- **[J]** Décision d'équipe : base de données = **MariaDB**.
- **[J]** Page **Statistiques** : tente la récupération et affiche une **erreur** quand aucun serveur ne répond.
- **[J]** Interface LINRJ **nettoyée** (plus de mentions de démo), états vides honnêtes.
- **[J]** Thème **Skynium (DESKY) + DESPRO** servi en local, en-tête **LINRJ**.
- **[J]** **Squelette Flask** monté (structure du TP3 de R309, 5 modèles SQLAlchemy, collecte factice) : l'appli démarre.
- **[J]** Dépôt commun **SAE-RJ** créé et rempli (code LINRJ, docs, fichiers du cours), SAÉ 3.02 sortie du dépôt perso de Jonathan.

### ⚠ Problème (J, 07/12) · Création du dépôt GitHub impossible depuis l'IA
- **Problème** : l'API GitHub refusait la création du dépôt (`403 Resource not accessible by integration`).
- **Solution** : Jonathan a créé le dépôt `SAE-RJ` à la main sur github.com, puis je l'ai attaché à ma session et rempli.

### ⚠ Problème (R, 07/12) · SSH refuse la connexion à la VM (« REMOTE HOST IDENTIFICATION HAS CHANGED »)
- **Problème** : l'empreinte de `192.168.122.101` gardée dans `known_hosts` ne correspondait plus (VM recréée / IP réattribuée).
- **Solution** : suppression de l'ancienne entrée avec `ssh-keygen -R <IP>`, puis reconnexion et acceptation de la nouvelle empreinte. La bonne IP de la VM est `192.168.122.100`.

### ⚠ Problème (R, 07/12) · `adminlinrj` n'est pas dans le fichier sudoers
- **Problème** : `sudo` refusé pour `adminlinrj` (Debian ne le donne pas quand un mot de passe root est défini à l'installation).
- **Solution** : passer en root avec `su -` pour les commandes d'administration.
