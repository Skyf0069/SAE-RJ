# Mail à M. Würbel · questions SAÉ 3.02 (prêt à envoyer)

**Objet :** SAÉ 3.02 (LINRJ) · nos questions

Bonjour Monsieur,

Merci d'avoir validé notre avancement aujourd'hui. Comme convenu, voici nos questions par mail. Je les ai regroupées par thème.

**Rendu**

1. Quelle est la date exacte du rendu ? Y a-t-il une soutenance ou une démonstration, et sous quelle forme ?
2. Que devons-nous rendre (le code, la documentation, un rapport) et où (AMeTICE, un dépôt Git) ?

**Architecture de test et déploiement**

3. Pour « installable sur une machine quelconque », comment comptez-vous le vérifier : vous l'installez vous-même, ou on le déploie devant vous ? Attendez-vous un script, un paquet, Docker ?
4. L'architecture de test (une VM application plus deux ou trois serveurs supervisés sur QamU) : faut-il la livrer, la décrire dans la documentation, ou simplement la montrer ?
5. À la mise en service chez un client, l'application doit-elle provisionner automatiquement les serveurs (créer le compte de collecte, poser la clé), ou un prérequis manuel documenté est-il accepté ?

**Réseau (notre point principal)**

6. Notre VM application est sur un réseau, les serveurs supervisés sur un autre, et les deux réseaux sont isolés. En plus, nous sommes tous les deux en `192.168.122.0/24` par défaut. Comment souhaitez-vous qu'ils communiquent, et qu'est-ce que QamU autorise : du routage, du NAT avec redirection de ports, ou un tunnel VPN ? Faut-il qu'un de nous change de plage d'adresses ?

**Collecte des données**

7. Pour lire les disques, nous nous connectons en SSH avec un compte dédié et une clé limitée à `cat /etc/fstab` et `df -k`. Est-ce que cette approche vous convient ?

**Modélisation des droits**

8. Pouvez-vous nous préciser le sens exact des privilèges (1, 2, 4) et des rôles (1, 2, 3) ? Nous avons supposé que le privilège 4 correspond à l'administration, mais nous voulons en être sûrs.

**Divers**

9. Pouvons-nous utiliser des bibliothèques comme Flask-Login, Flask-WTF et Paramiko, ou préférez-vous que nous restions au plus près du TP3 ?
10. Pour la gestion des utilisateurs, que doit-on pouvoir modifier : le nom, le mot de passe, le rôle ?
11. Nous avons prévu quelques garde-fous en plus (ping à l'ajout d'un serveur, impossibilité de supprimer le dernier administrateur, confirmations avant suppression). Est-ce bienvenu, ou préférez-vous que nous restions strictement au sujet ?

Pour information, nous avons choisi MariaDB comme base de données (nous le voyons aussi en R310).

Merci d'avance pour vos réponses.

Cordialement,
Jonathan BALBAS (et Rayane OUERTANI)
BUT Réseaux et Télécommunications, IUT de Luminy
