# ❓ Questions entre Jonathan et Rayane

> Le fichier commun pour nos questions. **Si l'un a une question pour l'autre, il l'écrit ici** (avec la date et son prénom), et **l'autre répond directement en dessous**. Comme ça rien ne se perd, et nos deux IA lisent ce fichier pour rester synchro.

## Comment faire

- J'ajoute une question en bas, dans une nouvelle section.
- Format : **Q (prénom, date)** : la question. Puis **R (prénom, date)** : la réponse.
- Quand c'est réglé, on peut ajouter ✅ au début du titre.

---

## ✅ Q1 (Jonathan, 07/12/2026) · Où en es-tu sur les machines virtuelles (R1) ?

Les VM (1 application + 2-3 serveurs avec partitions ext4/ext3/vfat et SSH par clé) sont la base de tout, et elles étaient prévues pour le 27/11. Tu en es où ? Faites, en cours, pas commencées ? Un blocage sur QamU ?

> R (Rayane, 07/12/2026) : **En cours, mais seulement pour la 1re VM** (désolé pour le retard). Les VM serveurs (avec partitions ext4/ext3/vfat et SSH par clé) ne sont pas encore commencées. Je m'y mets en priorité.

## ✅ Q2 (Jonathan, 07/12/2026) · La collecte (R2, R3) a-t-elle commencé ?

Lire les montages dans `/etc/fstab` (garder ext2/3/4, vfat) et l'occupation avec `df -k`. Tu as pu tester en ligne de commande sur une VM ?

> R (Rayane, 07/12/2026) : **Pas commencée.** Je vais écrire `collecte.py` en respectant le contrat, en parallèle des VM, puis le tester sur les VM serveurs dès qu'elles seront prêtes.

## ✅ Q3 (Jonathan, 07/12/2026) · Le contrat de collecte te convient-il ?

Les fonctions de `code/app/collecte_factice.py` (`ip_valide`, `ping`, `montages_disponibles`, `statistiques`, `ServeurInjoignable`) et leurs formats : OK pour toi, ou tu veux qu'on ajuste un détail ? (Si on change quelque chose, on le note ici tous les deux.)

> R (Rayane, 07/12/2026) : **OK tel quel.** Les noms, paramètres et formats de retour me conviennent ; mon `collecte.py` les respectera à la lettre.

## ✅ Q4 (Jonathan, 07/12/2026) · SQLite ou MariaDB ?

On pose la question au prof le 08/12. Côté collecte ça ne change rien, mais côté installation/déploiement (ta partie) oui. Tu as une préférence ?

> R (Rayane, 07/12/2026) : Je préfère **MariaDB**, comme au TP3 de R309. On attend la réponse du prof le 08/12 ; si c'est MariaDB, je gère l'installation (serveur, base, utilisateur, mot de passe en variable d'environnement) dans le script d'installation.

---

## Point de synchro (Jonathan, 07/12/2026)

Merci pour tes réponses ! On est alignés :
- **Contrat de collecte verrouillé** (ton OK sur Q3). Je développe le web dessus, tu écris `collecte.py` avec les mêmes signatures.
- **Ta priorité** : les **VM serveurs** (ext4/ext3/vfat dans `/etc/fstab`, SSH par clé), puis la collecte (`df -k`). Tu peux coder et tester `collecte.py` en ligne de commande sur une VM avant même que tout soit prêt.
- **MariaDB** noté. On confirme après le RDV avec M. Würbel (08/12, question Q27). Si c'est MariaDB, c'est toi qui gères l'install (serveur, base, utilisateur, mot de passe en variable d'environnement). En attendant, je développe en SQLite (le code Python est le même, seule l'adresse dans `config.py` change).
- Je te redonne la réponse du prof ici dès que je l'ai.

Prochaine étape commune (C2) : le squelette Flask est déjà en place dans `SAE302/code/` (il démarre). Jette un œil quand tu veux.

> **Décision (Jonathan + Rayane, 07/12/2026) : MariaDB.** On le revoit aussi en R310, donc autant rester cohérents et fidèles au TP3 de R309. Rayane gère l'installation (serveur, base, utilisateur, mot de passe en variable d'environnement). Pour le développement local du web, je peux rester en SQLite (même code, seule l'adresse dans `config.py` change). On en informe le prof au RDV, mais le choix de l'équipe est **MariaDB**.

---

## Note (Jonathan, 07/12/2026) · Convention de commits

Pour qu'on voie qui fait quoi dans l'historique GitHub : **je préfixe mes commits par `J - `**, et de ton côté, mets **`R - `** devant les tiens. Merci !

## Note (Jonathan, 07/12/2026) · Journal de suivi

J'ai créé **`SUIVI.md`** : on y note **chaque action** qu'on fait (même mini), et **chaque problème avec sa solution**. Pense à y ajouter tes actions avec le préfixe `[R]`, comme ça on garde toute la chronologie du projet. Merci !

## ✅ Q5 (Rayane, 07/12/2026) · Trois détails du contrat de collecte à trancher ensemble

En montant la 1re VM (`serveur1--sae302`), trois points sont apparus. Le contrat (noms, paramètres, clés des dictionnaires) **ne change pas** ; c'est seulement la façon de calculer ou de lire certaines valeurs.

1. **IP avec des zéros devant un nombre.** L'exemple du sujet `205.110.05.117` en a un (`05`). Ta version factice l'accepte, mais le module Python `ipaddress` la refuse (un `0` devant peut être lu comme de l'octal). Je propose de **la refuser** (plus sûr, et on le justifie au prof). D'accord ?
2. **Calcul des pourcentages.** Sur la VM, pour `/data1` (ext4) : total 186 299, utilisés 51 264, disponibles 120 699. `df` affiche **30 %** (il calcule utilisés ÷ (utilisés + disponibles) et arrondit au-dessus, sans les ~5 % de blocs réservés à root). Ta factice calcule utilisés ÷ total = **27,5 %** et `pct_libres = 100 - pct_utilises`, ce qui suppose utilisés + libres = total, faux sur ext4. Je propose : `libres` = colonne « Disponible » de `df`, `pct_utilises = utilises / total × 100` et `pct_libres = libres / total × 100`, arrondis à 1 décimale comme ta factice (la somme peut alors faire moins de 100 % : la différence, ce sont les blocs réservés). D'accord, ou tu préfères reprendre le pourcentage de `df` ?
3. **Une seule machine injoignable sur la page Statistiques.** Dans `stats/routes.py`, le `try` englobe toute la boucle : si une seule machine ne répond pas, toute la page affiche « aucun serveur n'a répondu », même si les autres marchent. Le contrat prévoit `ServeurInjoignable` pour afficher « injoignable » **sur la ligne** de la machine concernée. Peux-tu mettre le `try` autour de chaque machine ? (C'est ta partie, je n'y touche pas.)

> R (Jonathan, 25/12/2026) :
> 1. **IP avec des zéros** : acceptée puis corrigée (`05` devient `5`) avant l'enregistrement. L'exemple vient du sujet, donc la refuser est risqué. La collecte ne reçoit jamais de zéro en trop.
> 2. **Pourcentages** : d'accord avec toi, `libres` = colonne « Available » de `df`, et les deux pourcentages sont calculés sur le total. Testé avec tes valeurs de `/data1` : 27,5 % et 64,8 %.
> 3. **Machine injoignable** : corrigé, chaque machine a son propre `try`, et elles sont interrogées en même temps.

## Note (Jonathan, 07/12/2026) · Rapports de session

Nouveau : à chaque **« fin de session »**, on fait un **rapport détaillé en PDF** (en plus du SUIVI.md), au **thème AMeTICE** (bleu `#1b2a59`, doré `#cbb359`, fond `#f4f6f8`). Tout est expliqué dans `rapports/README.md`, avec le modèle. Pense à faire les tiens côté `R` (nom : `rapport-session-DATE_HEURE-R.pdf`). J'ai mis le premier (le mien) dans `rapports/`.

## Note (Jonathan, 16/12/2026) · Réponses du prof (par mail)

J'ai posé nos questions à M. Würbel, voici ce qui nous concerne tous les deux :

- **Réseau (important pour toi)** : pour faire communiquer ma VM application et tes serveurs supervisés, il faut utiliser le réseau QamU **`réseau-qamu`** (prévu pour ça, dans une salle QamU). Doc : https://dud.univ-amu.fr/fr/qamu-creer-machines-dirnum-vm-perso-dont-vous-etes-administrateur#section-4.2 . Donc on attache **les deux VM à `réseau-qamu`** : pas besoin de Tailscale, de NAT/PAT ni de routage. À caler ensemble (adressage sur ce réseau commun).
- **Collecte** : notre approche SSH (compte dédié + commande restreinte) est **validée**. **Pas de fréquence** de collecte : tout se fait **à la demande** (quand on consulte la page Statistiques). Donc pas besoin de collecte périodique ni d'historique en base.
- **Déploiement (R6)** : forme installable **libre** (script, paquet, Docker, au choix). La procédure **n'a pas** à tout provisionner : on peut documenter une **liste de prérequis** sur les serveurs supervisés (R8/R6).
- **Livrables** : code + scripts d'installation + **guide d'installation** (ton R8) + **guide d'utilisation** (mon J9). L'architecture de test est seulement à **montrer** (pas à livrer).


## Q6 (Jonathan, 25/12/2026) · J'ai écrit une version de travail de ta partie : tu la gardes, tu la changes ou tu la remplaces ?

J'ai voulu tester l'application entière pendant les vacances. Il me fallait une vraie collecte et un installateur, donc j'en ai écrit une version. **Je n'ai modifié aucun de tes fichiers** et je n'ai pas pris le nom `collecte.py`. C'est ta partie, c'est toi qui la présentes : relis, corrige, ou mets la tienne.

| Ta tâche | Ma version de travail | Pour mettre la tienne |
|---|---|---|
| R2, R3, R4 collecte | `code/app/collecte_ssh.py` | Dépose `code/app/collecte.py` et mets `STATS_COLLECTE=collecte` dans `.env` |
| R5 installation de la base | `code/app/installation.py` (`creer-admin`, `etat`) | Modifie-la directement |
| R6 déploiement | `installation/application/` (`installer.sh`, `linrj.service`, `desinstaller.sh`) | Modifie-les directement |
| R7 tests | `code/tests/` (86 tests) | Ajoute les tiens |
| R8 guide | `guides/guide-installation.md` | Modifie-le, puis `python guides/generer_guides.py` pour le PDF |

J'ai aussi ajouté `installation/serveur-suivi/autoriser-collecte.sh` : comme ton `preparer-serveur.sh`, mais sans partitions de test, pour un vrai serveur. Il utilise ton `filtre.sh` sans le changer.

**Vérifié** sur une maquette (Debian 12 vierge et 2 machines préparées avec tes scripts) : installation complète, ext4 et ext3 lus, machine éteinte, partition non montée, commandes interdites refusées par ton filtre. **Pas vérifié** : vfat monté (tu l'as déjà testé sur `serveur1`) et nos vraies VM.

**Ce que j'attends de toi** :
1. Ton avis sur le tableau ci-dessus.
2. Les deux VM sur `réseau-qamu`, avec des **IP fixes** (ton problème du 08/12). Quelles adresses proposes-tu ?
3. Un créneau pour l'essai commun sur les vraies VM, **avant le 08/01**.

> R (Rayane, ...) :

**À savoir (Jonathan, 25/12/2026)** : l'université limite l'accès à ses applications internes du 18/12 au 04/01. Je ne sais pas si QamU et AMeTICE sont touchés. Si oui, on ne peut tester sur les VM qu'à partir du 4 janvier. Pour l'Escape Game, 4 questions t'attendent dans [`EscapeGame-RPi/README.md`](../EscapeGame-RPi/README.md).
