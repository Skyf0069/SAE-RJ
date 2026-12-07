# ✉️ Mail à M. Würbel (NON ENVOYÉ)

> **Ce mail ne sera pas envoyé** (décision de Jonathan, 04/12/2026) : Jonathan pose les questions en face au rendez-vous du **mardi 08/12/2026**, avec la fiche [rdv-2026-12-08.md](rdv-2026-12-08.md). Le texte ci-dessous est gardé pour mémoire (il ne contient pas la question Q27 sur SQLite ou MariaDB).
>
> Version du 04/12/2026, remplace le brouillon du 04/11 (jamais envoyé non plus). Reprend les questions 🔴 et 🟠 de [QUESTIONS.md](QUESTIONS.md) (Q7 à Q20).

**Objet :** SAÉ 3.02 – Questions sur le rendu, le déploiement et la collecte (Jonathan BALBAS, Rayane OUERTANI)

Bonjour Monsieur,

Nous avançons sur la SAÉ 3.02 (statistiques disque centralisées) et, avant d'aller plus loin, nous aurions quelques questions.

**Rendu et évaluation**

1. Quelle est la date exacte du rendu ? Y aura-t-il une soutenance ou une démonstration (date, durée, forme) ?
2. Que faut-il rendre exactement (code, support d'installation, documentation, rapport) et sous quelle forme (archive sur AMeTICE, dépôt Git) ?
3. La note est-elle commune ou individuelle ? Faut-il indiquer qui a fait quoi ? Existe-t-il une grille d'évaluation ?
4. La rubrique « Nouvelles » du sujet recevra-t-elle des compléments ?

**Déploiement et architecture de test**

5. Comment le caractère « installable sur une machine quelconque » sera-t-il vérifié : installerez-vous l'application vous-même (sur quel système), ou la déployons-nous devant vous ? Une forme est-elle attendue (script, paquet, conteneur) ?
6. L'architecture de test (une machine virtuelle QamU pour l'application, deux ou trois pour les serveurs suivis) doit-elle être livrée, décrite dans la documentation, ou seulement montrée ?
7. Notre installation doit-elle aussi préparer les serveurs suivis (compte, clé SSH), ou peut-on les supposer prêts et le décrire dans la documentation ?

**Choix techniques**

8. Pour la collecte, nous interrogeons les serveurs en SSH avec un compte dédié non privilégié, une clé dédiée et une commande forcée qui n'autorise que `cat /etc/fstab` et `df -k`, sur le modèle du TP5 de R202. Cette solution vous convient-elle ?
9. Les points de montage disponibles doivent-ils être lus dans `/etc/fstab` ou dans les montages actifs ? Que faire d'une partition déclarée mais non montée ?
10. Pouvons-nous utiliser Flask-Login, Flask-WTF et Paramiko en plus de Flask et SQLAlchemy ?
11. Les statistiques sont-elles seulement lues en direct, ou faut-il en conserver un historique ?

**Fonctionnalités**

12. Pour la gestion des utilisateurs, quels champs doivent être modifiables (nom, mot de passe, rôle) ?
13. Nous avons ajouté quelques garde-fous (ping et test SSH à l'ajout d'un serveur, impossibilité de supprimer ou rétrograder le dernier administrateur, confirmation avant suppression, expiration de session). Sont-ils bienvenus, ou faut-il s'en tenir strictement au sujet ?

Merci d'avance pour vos réponses.

Bien cordialement,

Jonathan BALBAS et Rayane OUERTANI
BUT R&T 2e année
