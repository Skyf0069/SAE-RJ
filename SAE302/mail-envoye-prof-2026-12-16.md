# Mail envoyé à M. Würbel · 16/12/2026 (version de Jonathan)

> Trace du mail réellement envoyé (texte écrit par Jonathan, fautes corrigées). La version de travail avec toutes les questions est dans `mail-questions-prof-2026-12-08.md`.

**Objet :** SAÉ 3.02 (LINRJ) · nos questions

Bonjour Monsieur,

J'ai bien relu votre site web avant de vous envoyer ce mail, au cas où, et quelques questions persistent.

D'abord, que devons-nous rendre exactement ? Un code, une documentation, un rapport, autre chose ?

Ensuite, pour « installable sur une machine quelconque », comment comptez-vous le vérifier ? Vous l'installez de votre côté, on le déploie devant vous ? Faudra-t-il un script, un paquet, un conteneur Docker ?
Notre architecture de test, faudra-t-il vous la livrer, la décrire ou simplement la montrer ?
Pour la mise en service chez un client, l'application doit-elle provisionner automatiquement les serveurs (créer le compte de collecte, poser la clé SSH), ou un prérequis manuel documenté est-il accepté ?

Par la suite, ma VM et les VM de Rayane sont sur notre réseau QamU : est-ce que vous désirez que l'on essaie de les faire communiquer entre elles, ou que je bascule mon serveur sur le compte de Rayane ? S'il faut les faire communiquer, comment pourrait-on s'y prendre ? Via Tailscale ? La création d'un routage avec NAT/PAT ?

Enfin, pour la collecte, nous pensons à une connexion SSH avec un compte dédié à la lecture uniquement de /etc/fstab et df. Cette approche vous convient-elle, ou préféreriez-vous une simple connexion ? Une fréquence de collecte est-elle attendue ?

En vous remerciant pour vos réponses.

Cordialement,
BALBAS Jonathan et OUERTANI Rayane, R&T 2A / 3B
