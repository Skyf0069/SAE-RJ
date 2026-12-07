# 💬 Prompt à envoyer à l'IA de Rayane (avec le fichier `collecte_factice.py`)

> À copier-coller à l'assistant de Rayane, en joignant le fichier `collecte_factice.py`.

---

Bonjour, tu aides **Rayane** sur une SAÉ de BUT R&T (SAÉ 3.02, « Statistiques disque centralisées », enseignant M. Würbel). C'est un travail à deux : **Jonathan** fait la partie **web + base de données** (il a déjà monté le squelette de l'appli, nommée **LINRJ**), et **Rayane** fait la partie **Python : collecte des données, machines virtuelles, installation, tests, déploiement**.

Je te joins le fichier **`collecte_factice.py`**. C'est le **contrat d'interface** entre les deux parties : Jonathan a écrit une version *factice* (fausses données) avec ces fonctions, et son code web appelle exactement ces fonctions. **La partie de Rayane doit fournir un fichier `collecte.py` avec les mêmes noms, les mêmes paramètres et les mêmes formats de retour**, mais qui va vraiment chercher les infos sur les serveurs par SSH.

## Ce qu'on te demande d'aider Rayane à faire

1. **Monter l'architecture de test (priorité n°1, en retard)** : sur **QamU**, une machine virtuelle « application » et **2-3 machines virtuelles « serveurs »** Linux, avec plusieurs partitions de types différents (**ext4, ext3, vfat…**) déclarées dans `/etc/fstab`, et un accès **SSH par clé**.

2. **Écrire la vraie collecte `collecte.py`**, qui respecte **à la lettre** le contrat du fichier joint :
   - `ip_valide(texte) -> bool`
   - `ping(ip) -> bool`
   - `montages_disponibles(ip) -> list[dict]` (ex. `{"point": "/home", "fs": "ext4", "device": "/dev/sdb1"}`)
   - `statistiques(ip, points) -> list[dict]` (`total`, `utilises`, `libres` en **blocs de 1 Ko**, plus `pct_utilises` et `pct_libres`)
   - lever `ServeurInjoignable` quand un serveur ne répond pas en SSH.
   ⚠️ **Ne pas changer ces noms ni ces formats** sans prévenir Jonathan : tout le web est câblé dessus.

3. **La collecte doit être sécurisée**, sur le modèle du TP5 de R202 :
   - un **compte dédié non privilégié** (ex. `diskstat`) sur chaque serveur suivi,
   - une **paire de clés dédiée** sans phrase de passe,
   - une **commande forcée** dans `authorized_keys` qui n'autorise que deux commandes : **`cat /etc/fstab`** et **`df -k`**, et refuse tout le reste.
   - On lit `/etc/fstab`, on garde **ext2/ext3/ext4/vfat**, et on lit l'occupation avec `df -k`.

4. Préparer ensuite l'**installation** (créer la base et le premier administrateur) et le **déploiement** (`requirements`, script d'installation, service gunicorn + systemd, testé sur une machine vierge pour que l'appli soit « installable sur une machine quelconque »).

## Questions à clarifier (merci de nous répondre)

- **Où en est Rayane sur les machines virtuelles (R1) ?** Faites / en cours / pas commencées ?
- Même question pour la **collecte** (R2 et R3, lecture des montages et `df -k`).
- Préférence **SQLite ou MariaDB** pour la base ? (On pose la question au prof le 08/12 ; côté collecte, ça ne change rien, mais ça change l'installation.)
- Un **blocage** quelque part (accès QamU, SSH, droits) ?
- Rayane peut-il viser **R1 à R4 prêts au plus tard le 08/01/2027** ? (Jonathan en a besoin pour brancher la vraie collecte à la place de la factice.)

Merci ! Tu peux travailler en testant la collecte **en ligne de commande** sur les VM, tant qu'elle respecte le contrat du fichier joint. Quand c'est prêt, Rayane remplace la collecte factice de Jonathan par le vrai `collecte.py`.
