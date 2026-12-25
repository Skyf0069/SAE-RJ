# ⚖️ Répartition des tâches

> Jonathan : **web + base de données** · Rayane : **Python (collecte, installation, tests)**. Charges estimées : **Jonathan ≈ 34 h pour la version minimum + 4 h de bonus (J11)**, **Rayane ≈ 38 h** (tâches communes comptées pour les deux). **Rendu : mi-janvier 2027** (date exacte à demander le 08/12, Q7). Version tableur : [repartition.csv](repartition.csv).
>
> **Mise à jour du 04/12/2026 (2)** : planning de Jonathan refait selon [plan-jonathan.md](plan-jonathan.md). Tout l'essentiel tient **avant le 20/12 et après le 04/01** ; les vacances (21/12 au 03/01) sont une marge facultative (travail et Noël). Chaque tâche de Jonathan est marquée **Minimum** (doit marcher au rendu) ou **Bonus** (J11). Les tâches communes (C1, C2, C3) et celles de Rayane gardent leurs dates : **à revoir avec Rayane** (R1, R2, R3 sont dépassées ; J10 demande R1 à R4 prêts au plus tard le 08/01/2027).

| N° | Tâche | Qui | Échéance | Charge (h) | Exigences |
|---|---|---|---|---|---|
| C1 | Figer l'interface entre les deux parties (fonctions de collecte.py, voir architecture.md) | Jonathan et Rayane | 11/12/2026 | 1 | À faire en premier, ensemble |
| C2 | Mettre en place le dépôt, la structure Flask (application factory, blueprints vides) et la configuration | Jonathan et Rayane | 11/12/2026 | 2 | Base du TP3 de R309 |
| J1 | Modèle SQLAlchemy comme au TP3 de R309 (Mapped, mapped_column, méthodes statiques) : privilèges, rôles, utilisateurs, serveurs, montages suivis | Jonathan | 13/12/2026 | 3 | Minimum · ✅ Codé et testé le 25/12/2026 |
| J2 | Authentification : connexion, déconnexion, mots de passe hachés, redirection sans session | Jonathan | 15/12/2026 | 3 | Minimum · A1, A4 · ✅ Codé et testé le 25/12/2026 |
| J3 | Contrôle des droits côté serveur sur chaque route (décorateur), page de refus | Jonathan | 17/12/2026 | 2 | Minimum · A5, G13 · ✅ Codé et testé le 25/12/2026 |
| J4 | Gabarit commun, menu grisé selon les privilèges, page d'accueil | Jonathan | 18/12/2026 | 2 | Minimum · I1 à I4 · ✅ Codé et testé le 25/12/2026 |
| J5 | Gestion des utilisateurs (liste, ajout, modification, suppression) et garde-fou du dernier admin (suppression) | Jonathan | 05/01/2027 | 4 | Minimum · U1, G1, G6 ; peut être avancée pendant les vacances (facultatif) · ✅ Codé et testé le 25/12/2026 |
| J6 | Pages des serveurs : liste, ajout, modification de l'IP, suppression, messages d'erreur (sans le ping) | Jonathan | 20/12/2026 | 3 | Minimum · SV1 à SV4, G6, G8 · ✅ Codé et testé le 25/12/2026 |
| J7 | Pages des points de montage : choix du serveur, nom affiché, deux listes, ajout et suppression silencieux | Jonathan | 07/01/2027 | 4 | Minimum · M1 à M4 ; peut être avancée pendant les vacances (facultatif) · ✅ Codé et testé le 25/12/2026 |
| J8 | Page des statistiques : choix de plusieurs serveurs, tableau blocs et pourcentages, serveur injoignable sur sa ligne | Jonathan | 08/01/2027 | 3 | Minimum · ST1, ST2, G9 · ✅ Codé et testé le 25/12/2026 |
| J9 | Documentation : guide d'utilisation et schéma de la base | Jonathan | 10/01/2027 | 2 | Minimum · D3 · ✅ Codé et testé le 25/12/2026 |
| J10 | Brancher la vraie collecte de Rayane à la place de la collecte factice, essai sur les machines virtuelles QamU | Jonathan | 09/01/2027 | 2 | Minimum · dépend de R1 à R4 prêts au plus tard le 08/01/2027 · 🟠 Branché et testé sur une maquette le 25/12/2026 ; reste l'essai sur les VM QamU |
| J11 | Bonus : confirmations (G5), dernier admin non rétrogradable et pas d'auto-suppression (G2, G3), longueur du mot de passe (G10), ping et test SSH à l'ajout (SV5, G7), CSRF, expiration de session (G12), blocage (G11), finitions | Jonathan | 14/01/2027 | 4 | Bonus, seulement si le minimum est fini ; vacances ou 13-14/01 · ✅ Codé et testé le 25/12/2026 |
| R1 | Architecture de test : serveur d'application et 2-3 serveurs Linux avec partitions ext4, vfat…, accès SSH par clé | Rayane | 27/11/2026 | 5 | D1 · ✅ Fait par Rayane le 08/12/2026 |
| R2 | Collecte : connexion SSH, liste des montages filtrés (ext2, ext3, ext4, vfat) | Rayane | 04/12/2026 | 5 | M2 · 🟠 Version de travail écrite côté Jonathan le 25/12/2026 : à relire, corriger ou remplacer par Rayane |
| R3 | Collecte : statistiques df -k (blocs de 1 Ko, utilisés, libres, %), serveur injoignable | Rayane | 04/12/2026 | 4 | ST2 · 🟠 Version de travail écrite côté Jonathan le 25/12/2026 : à relire, corriger ou remplacer par Rayane |
| R4 | Validation de l'IP et ping à l'ajout d'un serveur | Rayane | 11/12/2026 | 2 | SV3, SV5 · 🟠 Version de travail écrite côté Jonathan le 25/12/2026 : à relire, corriger ou remplacer par Rayane |
| R5 | Commandes d'installation : création de la base et du premier administrateur obligatoire | Rayane | 11/12/2026 | 4 | A6 · 🟠 Version de travail écrite côté Jonathan le 25/12/2026 : à relire, corriger ou remplacer par Rayane |
| R6 | Déploiement : requirements, script d'installation, service (gunicorn + systemd), test sur une machine vierge | Rayane | 18/12/2026 | 5 | D2 · 🟠 Version de travail écrite côté Jonathan le 25/12/2026 : à relire, corriger ou remplacer par Rayane |
| R7 | Tests automatiques (pytest) : collecte, IP, droits par route, garde-fou du dernier admin | Rayane | 18/12/2026 | 4 | Tous les garde-fous (G1 à G14) · 🟠 Version de travail écrite côté Jonathan le 25/12/2026 : à relire, corriger ou remplacer par Rayane |
| R8 | Documentation : installation et configuration | Rayane | 08/01/2027 | 3 | D3 · 🟠 Version de travail écrite côté Jonathan le 25/12/2026 : à relire, corriger ou remplacer par Rayane |
| C3 | Recette commune sur l'architecture de test, corrections | Jonathan et Rayane | 12/01/2027 | 3 |  |

**Ordre conseillé** : C1 et C2 ensemble ; puis J1 à J4 et J6 avant le 20/12, et R1 à R5 en parallèle (Jonathan utilise une collecte factice tant que R2 et R3 ne sont pas prêts) ; puis J5, J7, J8 à partir du 04/01 ; puis J10 (vraie collecte) ; enfin la documentation et la recette. J11 (bonus) seulement si le reste est fini.
