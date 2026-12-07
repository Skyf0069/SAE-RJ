# 📘 Référence du sujet (site de M. Würbel)

> Résumé fidèle du site du prof, pour que les deux IA (Jonathan et Rayane) restent dans le périmètre du cours. Source :
> - https://eric-wurbel.pedaweb.univ-amu.fr/extranet/Enseignement/SAE302/SAE302.html
> - https://eric-wurbel.pedaweb.univ-amu.fr/extranet/Enseignement/SAE302/presentation.html
> **Maquettes de l'interface attendue** : `sources/images-sujet/` (5 écrans fournis par le prof). À suivre pour construire LINRJ.

## Ce que le sujet IMPOSE (ne pas s'en écarter)

- **Pile technique** : application web **Flask**, **ORM SQLAlchemy**, **blueprints** (modularisation), base du **TP3 de R309**. Le **SGBD n'est pas imposé** (on choisit MariaDB, choix d'équipe).
- **Menu / interface** (maquettes) : **Statistiques · Machines · Montages · Utilisateurs** (l'entrée Utilisateurs est grisée si pas le droit). On garde ce vocabulaire : « Machines » (pas « Serveurs »), « Montages ».
- **Utilisateurs, rôles, privilèges** (exact, section 3 du sujet) :
  - Champs utilisateur : **identifiant** (entier strictement positif), **nom**, **mot de passe** (encodé), **id du rôle**.
  - Privilèges (identifiant = puissance de 2) : **1** consultation des statistiques · **2** gestion des machines et des points de montage · **4** administration des utilisateurs.
  - Rôles : **1** utilisateur (priv 1) · **2** gestionnaire (priv 3 = 1+2) · **3** administrateur (priv 7). Un droit se teste par ET bit à bit.
  - Seuls les **administrateurs** (rôle 3) gèrent les utilisateurs et leurs droits.
- **Machines** (section 5) : liste ; **ajout** (nom + IP, on **contrôle que l'IP est valide**, erreur si le nom d'hôte existe déjà) ; **modification de l'IP seule** ; suppression.
- **Montages** (section 6) : sélectionner une machine, deux listes (disponibles ↔ suivis), boutons Ajouter / Supprimer. Systèmes de fichiers autorisés : **ext2, ext3, ext4, vfat**. Les partitions sont dans **/etc/fstab**.
- **Statistiques** (section 4) : blocs **totaux, utilisés, libres** avec **pourcentages**.

## Ce que le site NE précise PAS (→ à demander au prof)

- Date exacte du rendu, soutenance / démo.
- Ce qu'il faut rendre et où le déposer.
- Comment « installable sur une machine quelconque » est vérifié, et la forme du livrable (script, paquet, Docker).
- L'architecture de test : à livrer, décrire ou montrer.
- La collecte **par SSH** : **pas mentionnée** sur le site → c'est **notre choix** (compte dédié, clé, commande forcée, comme au TP5 de R202). À faire valider.
- La mise en service chez le client (provisionnement auto des machines ou prérequis manuel).
- Un historique des statistiques, ou seulement l'affichage en direct (le site ne parle que du direct).

## Déjà répondu par le site (NE PAS demander au prof)

- Les utilisateurs / rôles / privilèges (ci-dessus, tout est défini).
- Les systèmes de fichiers autorisés (ext2/3/4, vfat).
- Les opérations sur les machines et les montages.
- L'ORM (SQLAlchemy) et les blueprints.
