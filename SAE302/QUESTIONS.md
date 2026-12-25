# ❓ Points à clarifier

## Questions du 04/11/2026 (réponses de Jonathan)

| # | Question | Pourquoi | Réponse | État |
|---|---|---|---|---|
| Q1 | **Dates** : rendu, soutenance, démonstration ? | Pour mettre des échéances aux tâches | Mi-janvier 2027 (date exacte à demander) | 🟠 Partielle → date exacte et soutenance : **Q7** |
| Q2 | Comment l'application doit-elle **récupérer les statistiques** : SSH depuis l'application (proposé), ou un petit agent sur chaque serveur ? | Choix d'architecture, à faire valider par M. Würbel | Le plus simple, sûr et vu en cours : SSH avec clé dédiée et commande forcée, comme au TP5 de R202 | 🟠 Choix d'équipe fait, **validation du prof : Q11** |
| Q3 | **Architecture de test** : machines virtuelles de l'IUT, conteneurs Docker, ou vos PC ? | Tâche R1 | Machines virtuelles QamU | 🟠 Réglée côté équipe ; ce qu'il faut rendre/montrer : **Q10** |
| Q4 | Base **SQLite** (simple à déployer) ou **MariaDB/PostgreSQL** ? | Le sujet ne l'impose pas | « Le mieux » : SQLite retenue (aucun serveur à installer), MariaDB possible par la configuration | 🟠 Remise en question le 04/12/2026 : le code du TP3 de R309 (base imposée) utilise **MariaDB** → **Q27** |
| Q5 | Le **garde-fou** doit-il aussi empêcher de **rétrograder** le dernier administrateur (pas seulement de le supprimer) ? | Proposé dans A7, sinon on peut quand même perdre le dernier admin | Oui, et plein d'autres garde-fous : partie 8 du cahier des charges | ✅ Répondue (acceptation des ajouts par le prof : **Q18**) |
| Q6 | Que rend-on en plus du code (rapport, vidéo, WiKi) ? | Le sujet reçu ne le dit pas | Au moins le support d'installation de l'interface web ; le SSH des serveurs (dans la doc ou déjà en place ?) est à demander au prof | 🟠 Partielle → **Q8** (rendu) et **Q12** (serveurs suivis) |

> Le brouillon de mail du 04/11 n'a pas été envoyé : aucune réponse de M. Würbel pour l'instant. Ses questions sont reprises ci-dessous.
>
> **04/12/2026** : rendez-vous avec M. Würbel le **mardi 08/12/2026**. Jonathan pose les questions en face ; le mail ne sera pas envoyé. Fiche à imprimer : [rdv-2026-12-08.md](rdv-2026-12-08.md).

## Questions pour M. Würbel (04/12/2026)

🔴 **Bloquant** = sans réponse, risque de refaire du travail ou de rater le rendu · 🟠 **Important** = pèse sur la note · 🟢 **Confort** = utile, on peut décider seuls si pas de réponse.

| # | Priorité | Question | Pourquoi on la pose | Réponse |
|---|---|---|---|---|
| Q7 | 🔴 Bloquant | Quelle est la **date exacte du rendu** (« mi-janvier ») ? Y a-t-il une **soutenance ou une démonstration**, à quelle date, combien de temps, et sous quelle forme (démo en direct sur nos VM, diaporama) ? | Toutes nos échéances (doc le 08/01, recette le 12/01) reposent sur une date supposée, avec les vacances de Noël au milieu. | |
| Q8 | 🔴 Bloquant | **Que faut-il rendre exactement** (code, support d'installation, documentation, rapport écrit, vidéo) et **sous quelle forme** (archive sur AMeTICE, dépôt Git auquel vous avez accès, autre) ? | Le sujet ne parle d'aucun livrable : impossible de savoir si un rapport est attendu ni où déposer. | ✅ (16/12) **Code source + scripts d'installation**, un **guide d'installation** et un **guide d'utilisation**. Forme/dépôt non précisés ; pas de date de rendu donnée. |
| Q9 | 🔴 Bloquant | Comment sera vérifié le **« facilement déployable, installable sur une machine quelconque »** : installerez-vous l'application vous-même (sur quel système : Debian ?), ou la déployons-nous devant vous ? Une forme est-elle attendue (script d'installation, paquet pip, conteneur Docker…) ? | C'est la seule exigence de déploiement du sujet et elle est vague ; notre choix (script + gunicorn + systemd) doit correspondre à ce qui sera testé. | ✅ (16/12) **Il l'installe lui-même** ; forme installable **libre** (script, paquet, Docker). |
| Q10 | 🔴 Bloquant | **Architecture de test** : faut-il la **livrer** (scripts de création des VM, configurations), la **décrire** dans la documentation (schéma réseau, adressage), ou seulement la **montrer** en démonstration ? Une VM d'application et deux ou trois serveurs suivis sur QamU, est-ce suffisant ? | C'est la moitié du travail demandé ; sans savoir comment elle est évaluée, on ne sait pas quoi préparer pour la rendre. | ✅ (16/12) **Simplement la montrer** : elle sert à tester et à montrer le résultat final. |
| Q11 | 🔴 Bloquant | **Collecte des statistiques** : la solution SSH (compte dédié non privilégié, clé dédiée, commande forcée dans `authorized_keys` qui n'autorise que `cat /etc/fstab` et `df -k`, comme au TP5 de R202) vous convient-elle, ou attendez-vous autre chose (agent sur chaque serveur, SNMP…) ? | La collecte est déjà en cours de développement (R2-R3) : un refus tardif obligerait à la refaire. | ✅ (16/12) **Approche SSH validée** (compte dédié restreint). |
| Q12 | 🟠 Important | **Serveurs suivis** : notre support d'installation doit-il aussi **les préparer** (compte, clé, script de filtrage), ou peut-on supposer que c'est en place et le **décrire** dans la documentation ? | Fixe le périmètre du « déploiement » et la charge de Rayane (R6, R8). | ✅ (16/12) **Prérequis manuels acceptés** : l'installation ne fait pas forcément tout. |
| Q13 | 🟠 Important | **Montages disponibles** : faut-il les lire dans **`/etc/fstab`** (comme l'indique le sujet) ou dans la liste des **montages actifs** (`/proc/mounts`) ? Que faire d'une partition déclarée dans fstab mais non montée ? | `df -k` ne donne rien pour une partition non montée : les deux sources ne donnent pas le même résultat. | |
| Q14 | 🟠 Important | **Bibliothèques** : pouvons-nous utiliser des extensions en plus de Flask et SQLAlchemy (Flask-Login, Flask-WTF, Paramiko, gunicorn), ou faut-il rester au plus près du TP3 de R309 ? | Si c'est interdit, l'authentification, le CSRF et la connexion SSH sont à réécrire à la main. | |
| Q15 | 🟠 Important | **Évaluation individuelle** : la note est-elle commune au binôme ou individuelle ? Faut-il indiquer qui a fait quoi (rapport, historique Git, chacun présente sa partie à l'oral) ? | Nous avons partagé le travail (Jonathan : web + base, Rayane : collecte + déploiement) ; il faut que chacun puisse montrer sa part. | |
| Q16 | 🟠 Important | Y a-t-il une **grille d'évaluation** (poids du code, du déploiement, de l'architecture de test, de la documentation, de l'oral) ? | Pour mettre nos efforts là où ils comptent, à six semaines du rendu. | |
| Q17 | 🟠 Important | **Gestion des utilisateurs** : le sujet ne précise pas ce qu'on peut **modifier** (nom, mot de passe, rôle ?) et ne donne pas de maquette pour cette vue (la phrase « les informations conservées sont décrites dans cette section » semble incomplète). Avons-nous le choix ? | Seule partie du sujet sans maquette ni détail : risque d'oublier quelque chose d'attendu (tâche J5). | |
| Q18 | 🟠 Important | Nos **ajouts** (ping et test SSH à l'ajout d'un serveur, garde-fou du dernier administrateur, confirmation avant suppression, blocage après plusieurs échecs de connexion, expiration de session) sont-ils bienvenus, ou faut-il s'en tenir **strictement** au comportement décrit ? | Exemple : refuser un serveur qui ne répond pas au ping s'écarte du sujet (qui n'en parle pas) ; on veut un bonus, pas une pénalité. | |
| Q19 | 🟠 Important | Les statistiques sont-elles seulement **lues en direct** à chaque consultation, ou faut-il aussi **les conserver en base** (historique, évolution dans le temps) ? | Le sujet ne parle pas d'historique ; s'il est attendu, il faut une table, une collecte périodique et une page en plus. | |
| Q20 | 🟠 Important | La rubrique **« Nouvelles : à suivre… »** du sujet va-t-elle recevoir des **compléments** ? Comment serons-nous prévenus ? | Pour ne pas rater une consigne ajoutée en cours de route. | |
| Q21 | 🟢 Confort | Les **maquettes** (bandeau bleu, listes, boutons « < Ajouter ») sont-elles à reproduire à l'identique, ou le style est-il libre tant que les fonctions y sont ? | Choix du gabarit (J4). | |
| Q22 | 🟢 Confort | « IP bien formée » : **IPv4 seulement**, ou IPv6 aussi ? Un **nom d'hôte** à la place de l'IP est-il accepté ? | Règle de validation (R4). | |
| Q23 | 🟢 Confort | Faut-il servir l'application en **HTTPS** (certificat auto-signé) ou HTTP suffit-il pour l'architecture de test ? | Les mots de passe passent par le formulaire de connexion ; ajout possible au déploiement (R6). | |
| Q24 | 🟢 Confort | Des **tests automatiques** (pytest) sont-ils attendus ou valorisés ? | Tâche R7 prévue : savoir si elle compte. | |
| Q25 | 🟢 Confort | Est-il possible d'avoir un **point d'étape** avec vous avant les vacances de Noël pour montrer l'avancement ? | Corriger le tir tôt plutôt qu'au rendu. | Rendez-vous obtenu le 08/12/2026 (Jonathan). Reste à demander : un deuxième point début janvier, avant le rendu ? |
| Q26 | 🟢 Confort | Pouvons-nous **publier** le code (dépôt public) et une page de présentation du projet sur le site de notre équipe ? | Page `site/statistiques-disque.html` prête, mise en ligne en attente. | |
| Q27 | 🔴 Bloquant | **Base de données** : le TP3 de R309 (base imposée) utilise **MariaDB** (`mariadb+mariadbconnector`, utilisateur qamu). Pouvons-nous utiliser **SQLite**, ou faut-il **MariaDB comme au TP** ? | Le code Python est le même (seule l'adresse dans `config.py` change), mais l'installation et le déploiement « sur une machine quelconque » changent beaucoup (tâches R5, R6 de Rayane). Détail : [architecture.md](architecture.md). | |

➡️ Toutes les questions sont posées **à l'oral le 08/12/2026**, dans l'ordre de la fiche [rdv-2026-12-08.md](rdv-2026-12-08.md) (🔴 d'abord, Q27 comprise). Le mail [mail-prof.md](mail-prof.md) n'est pas envoyé.

## Réponses de M. Würbel (16/12/2026, par mail)

- **Rendu** : code source + scripts d'installation + un guide d'installation + un guide d'utilisation. Forme installable **libre** (script, paquet, Docker) ; il l'installe de son côté. *(Date de rendu exacte et soutenance : toujours pas donnée → reste Q7.)*
- **Architecture de test** : à **montrer** seulement (sert à tester et à présenter le résultat).
- **Mise en service** : la procédure ne fait pas tout, une **liste de prérequis** est acceptée.
- **Réseau (notre point principal)** : pour faire communiquer les VM dans une salle QamU, utiliser le réseau **`réseau-qamu`**, prévu pour ça. Doc : https://dud.univ-amu.fr/fr/qamu-creer-machines-dirnum-vm-perso-dont-vous-etes-administrateur#section-4.2 → **pas besoin de Tailscale ni de NAT/routage** : on attache les deux VM à ce réseau commun.
- **Collecte** : approche SSH **validée**. **Pas de fréquence** : tout se fait **uniquement à la demande** (donc pas d'historique à stocker, lecture en direct à la consultation → répond aussi à Q19).

## Choix faits le 25/12/2026, à confirmer (Jonathan, puis M. Würbel si besoin)

J'ai avancé sans attendre. Voici les choix à relire, du plus important au moins important.

| # | Choix fait | Pourquoi | À changer si |
|---|---|---|---|
| C1 | Le sujet appelle « identifiant » le **numéro** du compte (entier positif). C'est notre colonne `id`. Notre champ `identifiant` (texte, pour se connecter) est un **ajout** | Relu dans le sujet, section 3 : ma lecture du 16/12 était fausse | On veut coller au sujet mot pour mot : se connecter avec le `nom` et supprimer ce champ |
| C2 | Une IP avec des zéros en trop (`205.110.05.117`, exemple du sujet) est **acceptée puis corrigée** en `205.110.5.117` | Le sujet s'en sert dans sa maquette, mais `010` peut être lu en octal | Le prof veut qu'elle soit refusée |
| C3 | Une machine qui ne répond pas est **ajoutée quand même**, avec un avertissement (cahier des charges : refus) | Le sujet ne demande que le contrôle de l'IP ; le prof testera peut-être sans machine derrière | On préfère la refuser |
| C4 | Montages lus dans `/etc/fstab` ; une partition déclarée mais non montée est signalée sur sa ligne (Q13) | Le sujet parle de `/etc/fstab` | Le prof veut les montages actifs |
| C5 | Le tableau des machines garde nos boutons sur chaque ligne ; la page Montages suit la maquette (deux listes, `< Ajouter`, `Supprimer`) (Q21) | La règle « rien ne se passe sans sélection » n'a de sens qu'avec des listes | On veut reproduire aussi la maquette des machines |
| C6 | Pas de HTTPS (Q23), noté comme limite dans le guide | Réseau de test | Le prof le demande |

**Toujours sans réponse** : date du rendu et soutenance (Q7).
