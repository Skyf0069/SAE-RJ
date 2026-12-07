# 🗺️ Mon plan pour la SAÉ 3.02 (partie de Jonathan : web + base de données)

> Version 2 du 04/12/2026, après mes réponses : rendez-vous avec M. Würbel le **mardi 08/12/2026** (questions posées en face, le mail n'est pas envoyé : [rdv-2026-12-08.md](rdv-2026-12-08.md)), code du TP3 de R309 reçu, et **vacances non garanties** (travail et Noël).
> Ma partie : base de données, pages web, droits, documentation d'utilisation (tâches J1 à J11 de [repartition.md](repartition.md)). La partie de Rayane n'apparaît que là où elle touche la mienne.
> Hypothèses à confirmer : rendu vers le **15/01/2027** (Q7) ; je compte environ **10 à 12 h de travail par semaine** hors vacances, à cause des cours et de mon emploi (à corriger si c'est faux).

## 1. Où j'en suis (honnêtement)

**Fait (novembre 2026, avec Rayane)**
- Le **cahier des charges** : exigences du sujet numérotées, nos ajouts et 14 garde-fous ([cahier-des-charges.md](cahier-des-charges.md)).
- L'**architecture**, maintenant calquée sur le TP3 de R309 ([architecture.md](architecture.md)) : même `config.py`, même `create_app`, un dossier par module avec sa liste `blueprints`, modèles SQLAlchemy en `Mapped` / `mapped_column` avec méthodes statiques.
- Le **modèle de données** sur papier (5 tables) et l'**interface** avec la partie de Rayane (`collecte.py`).
- La **répartition** des tâches et les **questions** pour M. Würbel ([QUESTIONS.md](QUESTIONS.md)).

**Pas encore fait**
- **Aucune ligne de code.** Le code commence la semaine du 07/12.
- L'interface avec Rayane n'est pas encore figée ensemble (C1), le squelette n'existe pas (C2).

**Débloqué depuis le premier plan**
- Le code du TP3 de R309 est dans [sources/TP3_R309/](sources/TP3_R309/) (version de référence : `app_produits/`).

**Encore à décider**
- **Où mettre le code** : je propose par défaut un dossier `code/` dans ce dossier de la SAÉ (le dépôt est déjà versionné). À confirmer avec Rayane le 08/12 ou le 10/12. Point à vérifier : Rayane doit pouvoir y écrire (accès au dépôt, ou échange de fichiers).
- **SQLite ou MariaDB** (Q27) : voir la partie 4.

## 2. La version minimum (ce qui doit marcher au rendu)

D'après le sujet, voici ce qui **doit absolument marcher**. Tout le reste est du bonus.

| Fonction | Exigences | Tâche |
|---|---|---|
| Connexion obligatoire, déconnexion, mots de passe hachés | A1, A4 | J2 |
| Privilèges et rôles en base, droits vérifiés sur chaque route | A2, A3, A5 | J1, J3 |
| Menu sur toutes les pages, choix interdits grisés, page d'accueil | I1 à I4 | J4 |
| Serveurs : liste, ajout, modification de l'IP (bien formée), suppression, messages d'erreur | SV1 à SV4 | J6 |
| Points de montage : choix du serveur, deux listes (ext2, ext3, ext4, vfat), ajouter, supprimer | M1 à M4 | J7 |
| Statistiques : choix de plusieurs serveurs, blocs de 1 Ko, utilisés et libres en % | ST1, ST2 | J8 |
| Utilisateurs : liste, ajout, modification, suppression | U1 | J5 |
| Un premier administrateur à l'installation, sinon personne ne peut se connecter | A6, G4 | R5 (Rayane) |
| Installable et configurable, architecture de test | D1, D2 | R1, R6 (Rayane) |
| Documentation (au moins l'installation et l'utilisation) | D3 | R8, J9 |

Garde-fous gardés dans le minimum, parce qu'ils coûtent peu et évitent de casser la démonstration :
- **G1** (on ne supprime pas le dernier administrateur), **G6** (pas de doublons), **G8** (supprimer un serveur supprime ses montages), **G9** (un serveur injoignable n'empêche pas d'afficher les autres), **G13** (une URL interdite est refusée).

**En bonus (tâche J11), seulement s'il reste du temps**, dans cet ordre :
1. G5 : confirmation avant suppression.
2. G2 et G3 : ne pas rétrograder le dernier administrateur, ne pas se supprimer soi-même.
3. G10 : longueur minimale du mot de passe.
4. SV5 et G7 : ping et test SSH à l'ajout d'un serveur (avec `ping` de Rayane).
5. Protection CSRF (Flask-WTF si Q14 le permet).
6. G12 (session qui expire) et G11 (blocage après plusieurs échecs).
7. Finitions : style proche des maquettes, captures dans la documentation.

## 3. Mon planning

Tout l'essentiel tient **avant le 20/12** et **après le 04/01**. Les vacances (21/12 au 03/01) sont une **marge facultative** : rien d'obligatoire n'y est prévu.

| Étape | Ce que je livre | Dépend de | Échéance | Charge |
|---|---|---|---|---|
| RDV | Rendez-vous avec M. Würbel, réponses notées | Rien | **08/12/2026** | 1 h |
| C1 (ensemble) | Signatures de `collecte.py` figées, `collecte_factice.py` | Rayane | **11/12/2026** | 1 h |
| C2 (ensemble) | `code/` créé, squelette du TP3 (`config.py`, `run.py`, `create_app`, 5 modules avec leur liste `blueprints`) qui démarre | Choix du dépôt | **11/12/2026** | 2 h |
| J1 | Les 5 modèles avec leurs méthodes statiques ; **je les donne à Rayane** pour R5 | C2 | **13/12/2026** | 3 h |
| J2 | Connexion, déconnexion, mots de passe hachés, redirection sans session | J1 ; Q14 | **15/12/2026** | 3 h |
| J3 | Décorateur de droits sur chaque route, page de refus | J2 | **17/12/2026** | 2 h |
| J4 | `base.html` avec le menu grisé, page d'accueil | J3 | **18/12/2026** | 2 h |
| J6 | Pages des serveurs (sans le ping) | J4 ; `ip_valide` (factice sinon) | **20/12/2026** | 3 h |
| *Vacances* | *Facultatif : J5 puis J7 en avance, avec la collecte factice* | | *21/12 au 03/01* | |
| J5 | Pages des utilisateurs, avec G1 | J4 ; Q17 | **05/01/2027** | 4 h |
| J7 | Pages des points de montage | J6 ; collecte factice ; Q13 | **07/01/2027** | 4 h |
| J8 | Page des statistiques | J6, J7 | **08/01/2027** | 3 h |
| J10 | Vraie collecte de Rayane branchée, essai sur QamU | R1 à R4 prêts **au plus tard le 08/01** | **09/01/2027** | 2 h |
| J9 | Guide d'utilisation et schéma de la base | J5 à J8 ; Q8 | **10/01/2027** | 2 h |
| C3 (ensemble) | Recette sur l'architecture de test, corrections | Tout | **12/01/2027** | 3 h |
| J11 (bonus) | Garde-fous en plus et finitions (liste ci-dessus) | Minimum fini | Vacances ou 13-14/01 | 4 h |

**Total** : environ 35 h pour le minimum (rendez-vous compris), plus 4 h de bonus.

### Semaine par semaine

| Semaine | Ce que je fais | Charge |
|---|---|---|
| **07/12 au 13/12** | Rendez-vous le 08/12. C1 et C2 avec Rayane (au plus tard le 11/12), puis J1. | ≈ 7 h |
| **14/12 au 20/12** | J2, J3, J4, J6. **Le 20/12 : on se connecte, le menu suit les droits, on gère les serveurs.** Point avec Rayane sur R1 à R5 avant les vacances. | ≈ 10 h |
| **21/12 au 03/01** (vacances) | Rien d'obligatoire. Si j'ai du temps : J5, puis J7, puis le bonus. | 0 à 8 h |
| **04/01 au 10/01** | J5, J7, J8, J10 et J9. **Semaine la plus chargée** (≈ 15 h) si rien n'a été fait pendant les vacances. | ≈ 7 à 15 h |
| **11/01 au 15/01** | C3 le 12/01, corrections, bonus si le temps le permet, rendu. | ≈ 3 à 7 h |

### Si ça déborde

- Si le **20/12** n'est pas tenu : J6 passe au 04/01, et la semaine du 04/01 devient trop chargée. Il faut alors que je fasse au moins J6 pendant les vacances.
- Si le **rendu tombe avant le 15/01** (Q7) : J11 saute entièrement, la documentation reste courte (une page par fonction), la recette se fait la veille.
- Si la vraie collecte n'est **pas prête le 08/01** : je présente avec la collecte factice et je le dis au prof. C'est un risque pour la note, à éviter en priorité.

## 4. SQLite ou MariaDB : ce que chaque choix change

Le TP3 de R309 utilise **MariaDB** ; nous avions retenu **SQLite**. Je ne tranche pas : je pose la question **Q27** au prof le 08/12. Le détail est dans [architecture.md](architecture.md).

- **Pour mon code : rien.** J'écris les modèles comme au TP3 (`String(n)` avec une longueur partout), ils marchent avec les deux bases. Seule l'adresse dans `config.py` change.
- **Pour l'installation (Rayane, R5 et R6)** :
  - Avec **SQLite**, le script crée un fichier, rien d'autre à installer. C'est le plus simple pour « installable sur une machine quelconque ».
  - Avec **MariaDB**, le script doit installer le serveur MariaDB (ou en exiger un), créer la base et un utilisateur, gérer un mot de passe de plus, et installer le connecteur Python `mariadb`, qui demande en général une bibliothèque du système. C'est plus long à écrire et à tester sur une machine vierge, mais identique au TP3.
- En attendant la réponse, je développe avec SQLite (rien à installer sur mon poste).

## 5. Ce que j'attends de Rayane, et quand

| Quand | Quoi | Pourquoi |
|---|---|---|
| **08/12 ou 10/12** | Choix du dépôt (`code/` proposé) et accès pour lui | Pour C2 |
| **11/12/2026** | C1 et C2 ensemble | Je ne peux pas commencer les pages sans |
| **13/12/2026** | Je lui donne les modèles (J1) | Pour la création du premier admin (R5) |
| **20/12/2026** si possible | `ip_valide` (R4) et la commande d'installation (R5) | Pages des serveurs, premier admin pour tester |
| **08/01/2027** au plus tard | Machines virtuelles prêtes (R1) et vraie collecte (R2, R3) | Pour J10 le 09/01, avant la recette |
| **Au fil de l'eau** | Ses tests (R7) sur les droits et le garde-fou du dernier admin | Ils testent mon code |

> Les dates de Rayane (R1 à R8) sont à revoir avec lui : R1 (27/11), R2 et R3 (04/12) sont dépassées et je ne sais pas où il en est.

## 6. Après le rendez-vous du 08/12

1. Recopier les réponses de la fiche dans la colonne Réponse de [QUESTIONS.md](QUESTIONS.md).
2. Ajuster ce plan, [repartition.md](repartition.md) et le cahier des charges (bonus acceptés ou non, base de données, forme du rendu).
3. Confirmer avec Rayane le dossier `code/` et lancer C1 et C2.
