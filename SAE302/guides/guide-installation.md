# Guide d'installation de LINRJ

LINRJ est une application web qui affiche, au même endroit, l'occupation des disques de plusieurs serveurs GNU/Linux. Ce guide explique comment l'installer sur une machine, puis comment lui faire suivre d'autres machines.

## 1. Ce qu'il faut

| Machine | Rôle | Système | Prérequis |
|---|---|---|---|
| **Machine application** (une seule) | Fait tourner LINRJ et sa base MariaDB | Debian 12 ou plus récent (ou Ubuntu) | Accès root, Internet pendant l'installation |
| **Machines suivies** (autant qu'on veut) | Leurs partitions sont affichées par LINRJ | GNU/Linux avec `/etc/fstab` | Accès root, serveur SSH (`openssh-server`) actif |

La machine application doit pouvoir joindre chaque machine suivie sur le port **22** (SSH). Dans une salle QamU, il faut brancher toutes les machines virtuelles sur le réseau **`réseau-qamu`**.

```
Navigateur ──HTTP (port 8000)──> Machine application ──SSH (port 22)──> Machine suivie 1
                                 Flask + MariaDB      ──SSH (port 22)──> Machine suivie 2
```

> Donnez une adresse IP **fixe** aux machines suivies. LINRJ les retrouve par leur IP : si le DHCP la change, il faut la corriger dans la page Machines.

## 2. Installer l'application

Copier les dossiers `code/` et `installation/` sur la machine application (l'un à côté de l'autre), puis, **en root** :

```bash
sh installation/application/installer.sh
```

Le script installe Python et MariaDB, crée la base, le compte système `linrj`, la configuration, la clé SSH de collecte et le service. Il demande ensuite **l'identifiant et le mot de passe du premier administrateur** (8 caractères au moins). Sans administrateur, l'installation ne se termine pas : personne ne pourrait gérer l'application.

À la fin, il affiche **l'adresse de l'application** et **la clé publique** à utiliser à l'étape 3.

Réglages possibles, à écrire devant la commande :

| Réglage | Rôle | Valeur par défaut |
|---|---|---|
| `LINRJ_PORT` | Port de l'application | `8000` |
| `LINRJ_DOSSIER` | Dossier d'installation | `/opt/linrj` |
| `LINRJ_ADMIN` | Identifiant de l'administrateur | demandé |
| `STATS_ADMIN_MDP` | Son mot de passe (installation automatique) | demandé, sans l'afficher |

```bash
LINRJ_PORT=80 sh installation/application/installer.sh
```

## 3. Préparer chaque machine suivie

LINRJ se connecte avec un compte réservé, `diskstat`, qui **ne peut faire que deux choses** : lire `/etc/fstab` et lancer `df -k`. Il n'a ni mot de passe, ni sudo, ni terminal.

Copier le dossier `installation/serveur-suivi/` sur la machine à suivre, puis, **en root**, avec la clé publique affichée à l'étape 2 :

```bash
sh autoriser-collecte.sh "ssh-ed25519 AAAA... linrj-collecte"
```

Pour revoir la clé publique, sur la machine application :

```bash
cat /opt/linrj/ssh/diskstat_key.pub
```

**Pour des machines de test**, `preparer-serveur.sh` fait la même chose et crée en plus deux petites partitions (`/data1` en ext4, `/data2` en ext3, ext2 ou vfat). Il modifie `/etc/fstab` : à ne pas lancer sur un vrai serveur.

## 4. Vérifier

Sur la machine application, en root (remplacer l'adresse) :

```bash
runuser -u linrj -- ssh -i /opt/linrj/ssh/diskstat_key -o UserKnownHostsFile=/opt/linrj/ssh/known_hosts diskstat@192.168.122.100 'df -k'
```

La commande affiche les partitions. Avec `ls` à la place de `df -k`, la réponse doit être « commande refusée ».

Ouvrir ensuite l'adresse de l'application, se connecter, et ajouter la machine dans la page **Machines**.

## 5. Configurer

La configuration est dans `/opt/linrj/code/.env` (lisible seulement par root et par l'application). Après un changement : `systemctl restart linrj`.

| Variable | Rôle |
|---|---|
| `STATS_DB_URI` | Adresse de la base. Dans le mot de passe, `@` s'écrit `%40` et `!` s'écrit `%21` |
| `STATS_SECRET` | Clé qui signe les sessions. La changer déconnecte tout le monde |
| `STATS_COLLECTE` | `collecte_ssh` (vraies machines) ou `collecte_factice` (fausses données, pour une démonstration) |
| `STATS_SSH_UTILISATEUR` | Compte utilisé sur les machines suivies (`diskstat`) |
| `STATS_SSH_CLE` | Clé privée de collecte |
| `STATS_SSH_HOTES_CONNUS` | Fichier des empreintes des machines déjà vues |
| `STATS_SSH_DELAI` | Secondes d'attente avant de dire qu'une machine est injoignable |
| `STATS_SESSION_MINUTES` | Minutes sans activité avant déconnexion |

Le port se change en relançant l'installateur avec `LINRJ_PORT`.

## 6. Au quotidien

| Besoin | Commande (en root) |
|---|---|
| État du service | `systemctl status linrj` |
| Messages d'erreur | `journalctl -u linrj -n 50` |
| Redémarrer | `systemctl restart linrj` |
| Mettre à jour | Remplacer `code/` et `installation/`, puis relancer `installer.sh` (base, comptes et clé sont gardés) |
| Sauvegarder la base | `mariadb-dump linrj > linrj.sql` |
| Désinstaller | `sh installation/application/desinstaller.sh` (demande confirmation) |

**Mot de passe administrateur perdu** : créer un autre administrateur, puis changer l'ancien dans la page Utilisateurs.

```bash
cd /opt/linrj/code && runuser -u linrj -- ../venv/bin/flask --app run creer-admin
```

## 7. Problèmes fréquents

| Ce qu'on voit | Cause probable | Solution |
|---|---|---|
| « Injoignable » dans les statistiques | Machine éteinte, IP changée ou port 22 fermé | Tester avec la commande de l'étape 4 |
| « répond au ping, mais pas à la collecte SSH » | Étape 3 pas faite, ou mauvaise clé publique | Relancer `autoriser-collecte.sh` avec la bonne clé |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` | Machine réinstallée, ou autre machine à la même adresse | Si c'est normal : `ssh-keygen -R ADRESSE_IP -f /opt/linrj/ssh/known_hosts` |
| « Non monté sur la machine » | La partition est dans `/etc/fstab` mais n'est pas montée | `mount -a` sur la machine suivie |
| La page ne s'ouvre pas | Service arrêté ou port déjà pris | `journalctl -u linrj -n 50`, ou un autre `LINRJ_PORT` |
| `Unknown column 'utilisateurs.identifiant'` | Base créée par une version de développement d'avant le 16/12/2026 | Base de test seulement : `mariadb -e "DROP DATABASE linrj"`, supprimer `.env`, relancer `installer.sh` |

## 8. Sécurité, en bref

- Mots de passe **hachés** (scrypt), jamais enregistrés en clair.
- Droits vérifiés **sur chaque page** par le serveur, pas seulement dans le menu.
- 5 échecs de connexion bloquent l'identifiant pendant 5 minutes depuis cette adresse.
- La clé SSH ne permet que de lire `/etc/fstab` et `df -k`, même si elle est volée.
- L'application tourne avec un compte sans droits, qui ne peut pas modifier son propre code.
- LINRJ répond en **HTTP** : les mots de passe circulent en clair sur le réseau. Cela convient à un réseau de test. Ailleurs, il faut mettre un serveur HTTPS (nginx ou Apache) devant.
