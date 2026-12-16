# Mail à M. Würbel · questions SAÉ 3.02 (révisé le 16/12 après relecture de son site)

> Relecture de sa page de présentation (presentation.html) : les privilèges/rôles, la collecte SSH (subprocess/paramiko), le SGBD libre et les bibliothèques (flask-login, bcrypt) y sont déjà. On ne garde que ce qui n'y figure pas.

**Objet :** SAÉ 3.02 (LINRJ) · nos questions

Bonjour Monsieur,

Un point d'avancement d'abord : notre application LINRJ tourne maintenant sur une VM avec MariaDB, avec l'authentification et la gestion des machines, des points de montage et des utilisateurs. Nous avons relu votre page de présentation, donc voici seulement ce qui n'y figure pas.

**Rendu**

1. Quelle est la date exacte du rendu ? Y a-t-il une soutenance ou une démonstration ?
2. Que devons-nous rendre (code, documentation, rapport) et où (AMeTICE, dépôt Git) ?

**Déploiement et architecture de test**

3. Pour « installable sur une machine quelconque », comment comptez-vous le vérifier : vous l'installez, ou on le déploie devant vous ? Attendez-vous un script, un paquet, Docker ?
4. L'architecture de test (une VM application plus deux ou trois serveurs supervisés) : faut-il la livrer, la décrire, ou simplement la montrer ?
5. À la mise en service chez un client, l'application doit-elle provisionner automatiquement les serveurs (créer le compte de collecte, poser la clé), ou un prérequis manuel documenté est-il accepté ?

**Réseau (notre point principal)**

6. Ma VM application et les serveurs supervisés de mon binôme sont sur des réseaux isolés, tous deux en 192.168.122.0/24 par défaut. Comment souhaitez-vous qu'ils communiquent, et qu'est-ce que QamU autorise : routage, NAT avec redirection de ports, ou tunnel VPN ? Faut-il qu'un de nous change de plage d'adresses ?

**Collecte**

7. Pour la collecte, nous prévoyons une connexion SSH avec un compte dédié limité à la lecture de `/etc/fstab` et à `df`. Cette approche vous convient-elle, ou préférez-vous une simple connexion (subprocess ou paramiko) sans restriction ? Y a-t-il une fréquence de collecte attendue ?

Pour information : nous avons choisi MariaDB (vous ne l'imposez pas), nous suivons vos privilèges (1, 2, 4) et vos rôles (1, 2, 3), et nous utilisons flask-login et bcrypt comme vous le suggérez.

Merci d'avance pour vos réponses.

Cordialement,
Jonathan BALBAS (et Rayane OUERTANI)
BUT Réseaux et Télécommunications, IUT de Luminy
