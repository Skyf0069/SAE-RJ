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
