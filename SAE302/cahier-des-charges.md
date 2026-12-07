# 📋 Cahier des charges

> **S** = imposé par le sujet · **É** = ajouté par l'équipe (notes de Jonathan du 04/11/2026)

## 1. Accès et droits

| # | Exigence | Origine |
|---|---|---|
| A1 | Seuls les utilisateurs **enregistrés et authentifiés** accèdent à l'application ; sans session, toute page **redirige vers la page de connexion** | S |
| A2 | Privilèges = puissances de 2 : **1** consultation des statistiques, **2** gestion des serveurs et des points de montage, **4** administration des utilisateurs | S |
| A3 | Rôles = OU bit à bit des privilèges : **utilisateur** (1), **gestionnaire** (3), **administrateur** (7) ; seul l'administrateur gère les utilisateurs | S |
| A4 | Utilisateurs, rôles et privilèges stockés **en base** ; un utilisateur = identifiant, nom, mot de passe **haché**, id du rôle | S |
| A5 | **Droits vérifiés côté serveur sur chaque URL** : un utilisateur qui tape directement l'adresse d'une page interdite reçoit un refus. Griser le menu ne suffit pas | É |
| A6 | À l'installation, **un premier compte administrateur** est créé, sinon personne ne peut rien gérer | É |
| A7 | **Garde-fou** : impossible de supprimer (ou de rétrograder) le **dernier administrateur** | É |

## 2. Interface

| # | Exigence | Origine |
|---|---|---|
| I1 | Sur **toutes les pages**, un menu en haut : Statistiques, Serveurs, Montages, Utilisateurs, Déconnexion | S |
| I2 | Les choix non autorisés **apparaissent grisés et inactifs** ; « Déconnexion » seulement si une session est en cours | S |
| I3 | On peut quitter une opération à tout moment pour une autre | S |
| I4 | Page d'accueil : un message de bienvenue | S |
| I5 | Informations **synthétiques et simples** à lire | É |

## 3. Statistiques

| # | Exigence | Origine |
|---|---|---|
| ST1 | Choisir **un ou plusieurs serveurs** dans une liste avant l'affichage | S |
| ST2 | Pour chaque partition suivie de chaque serveur : **nombre total de blocs de 1 Ko**, **blocs utilisés et %**, **blocs libres et %** | S |

## 4. Serveurs (privilège 2)

| # | Exigence | Origine |
|---|---|---|
| SV1 | Liste des serveurs (nom, adresse IP), avec **Ajouter**, **Modifier**, **Supprimer** | S |
| SV2 | Ajout : nom + IP, puis la même vue réaffichée, à jour ou avec un **message d'erreur** | S |
| SV3 | Modification de **l'IP uniquement**, après contrôle qu'elle est **bien formée** ; retour à la liste, avec un message si erreur | S |
| SV4 | Suppression du serveur sélectionné, liste réaffichée | S |
| SV5 | **Ping** à l'ajout d'un serveur, pour vérifier qu'il répond | É |

## 5. Points de montage (privilège 2)

| # | Exigence | Origine |
|---|---|---|
| M1 | Choisir d'abord le serveur ; **afficher le nom du serveur** qu'on est en train de modifier | S + É |
| M2 | Deux listes : montages **suivis** et montages **disponibles** sur le serveur, uniquement les systèmes de fichiers **ext2, ext3, ext4, vfat** | S |
| M3 | **< Ajouter** un montage disponible aux suivis ; **Supprimer** un montage suivi | S |
| M4 | Erreurs **silencieuses** : rien ne se passe sans sélection, ou si le montage est déjà suivi | S |

## 6. Utilisateurs (rôle administrateur)

| # | Exigence | Origine |
|---|---|---|
| U1 | Liste des utilisateurs, avec **Ajouter**, **Modifier**, **Supprimer** | S |
| U2 | Garde-fou du dernier administrateur (voir A7) | É |

## 7. Déploiement

| # | Exigence | Origine |
|---|---|---|
| D1 | **Architecture de test** réduite : un serveur d'application et quelques serveurs suivis | S |
| D2 | **Installable sur une machine quelconque** et **configurable** (fichier de configuration) | S |
| D3 | **Documentation** : installation, configuration, utilisation | É |
| D4 | Python + Flask + SQLAlchemy + blueprints (TP3 de R309) | S |

## 8. Garde-fous (É, demandés par Jonathan le 04/11)

| # | Garde-fou |
|---|---|
| G1 | Impossible de **supprimer** le dernier administrateur |
| G2 | Impossible de **rétrograder** le dernier administrateur (changer son rôle) |
| G3 | Un utilisateur ne peut pas **se supprimer lui-même** ni **retirer ses propres droits d'administration** |
| G4 | L'installation **ne se termine pas sans compte administrateur**, avec un mot de passe choisi (aucun mot de passe par défaut) |
| G5 | **Confirmation** avant toute suppression (serveur, utilisateur) |
| G6 | Pas de **doublons** : nom d'utilisateur unique, nom et IP de serveur uniques, montage suivi une seule fois par serveur |
| G7 | IP **bien formée** obligatoire ; à l'ajout, **ping et test de connexion SSH** : en cas d'échec, message d'erreur clair |
| G8 | Supprimer un serveur supprime aussi **ses montages suivis** |
| G9 | Serveur **injoignable** pendant la consultation : message sur sa ligne, sans bloquer les autres serveurs ni faire planter la page |
| G10 | Mot de passe d'une **longueur minimale**, jamais affiché, toujours haché |
| G11 | **Blocage temporaire** après plusieurs échecs de connexion (contre les attaques par force brute) |
| G12 | **Session qui expire** après une période d'inactivité |
| G13 | Toute URL interdite renvoie un **refus** (voir A5), même tapée à la main |
| G14 | Côté serveurs suivis : **compte non privilégié** et **commande forcée** qui n'autorise que la lecture de `/etc/fstab` et `df -k` |
