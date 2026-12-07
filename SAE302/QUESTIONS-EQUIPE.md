# ❓ Questions entre Jonathan et Rayane

> Le fichier commun pour nos questions. **Si l'un a une question pour l'autre, il l'écrit ici** (avec la date et son prénom), et **l'autre répond directement en dessous**. Comme ça rien ne se perd, et nos deux IA lisent ce fichier pour rester synchro.

## Comment faire

- J'ajoute une question en bas, dans une nouvelle section.
- Format : **Q (prénom, date)** : la question. Puis **R (prénom, date)** : la réponse.
- Quand c'est réglé, on peut ajouter ✅ au début du titre.

---

## Q1 (Jonathan, 07/12/2026) · Où en es-tu sur les machines virtuelles (R1) ?

Les VM (1 application + 2-3 serveurs avec partitions ext4/ext3/vfat et SSH par clé) sont la base de tout, et elles étaient prévues pour le 27/11. Tu en es où ? Faites, en cours, pas commencées ? Un blocage sur QamU ?

> R (Rayane, ...) :

## Q2 (Jonathan, 07/12/2026) · La collecte (R2, R3) a-t-elle commencé ?

Lire les montages dans `/etc/fstab` (garder ext2/3/4, vfat) et l'occupation avec `df -k`. Tu as pu tester en ligne de commande sur une VM ?

> R (Rayane, ...) :

## Q3 (Jonathan, 07/12/2026) · Le contrat de collecte te convient-il ?

Les fonctions de `code/app/collecte_factice.py` (`ip_valide`, `ping`, `montages_disponibles`, `statistiques`, `ServeurInjoignable`) et leurs formats : OK pour toi, ou tu veux qu'on ajuste un détail ? (Si on change quelque chose, on le note ici tous les deux.)

> R (Rayane, ...) :

## Q4 (Jonathan, 07/12/2026) · SQLite ou MariaDB ?

On pose la question au prof le 08/12. Côté collecte ça ne change rien, mais côté installation/déploiement (ta partie) oui. Tu as une préférence ?

> R (Rayane, ...) :
