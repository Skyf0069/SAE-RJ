# Guide d'utilisation de LINRJ

LINRJ affiche l'occupation des disques de plusieurs serveurs GNU/Linux. On choisit des machines, et l'application va lire leurs partitions **à l'instant** : il n'y a pas d'historique.

## 1. Se connecter

Ouvrir l'adresse donnée par l'administrateur, puis saisir son identifiant et son mot de passe. Il n'y a pas d'inscription : c'est un administrateur qui crée les comptes.

![Page de connexion](captures/connexion.png)

- Après **5 erreurs**, l'identifiant est bloqué pendant 5 minutes.
- Après **30 minutes sans activité**, il faut se reconnecter.
- Pour quitter : **Déconnexion**, en haut à droite.

## 2. Ce que chaque rôle peut faire

| Page | Utilisateur | Gestionnaire | Administrateur |
|---|---|---|---|
| Statistiques | oui | oui | oui |
| Machines | non | oui | oui |
| Montages | non | oui | oui |
| Utilisateurs | non | non | oui |

Les pages interdites restent visibles dans le menu, mais **grisées**. Ici, le compte « Visiteur » a le rôle utilisateur :

![Menu grisé](captures/menu-grise.png)

Si on tape quand même l'adresse d'une page interdite, l'application répond « Accès refusé ».

## 3. Consulter les statistiques

1. Ouvrir **Statistiques**.
2. Cocher une ou plusieurs machines, puis **Afficher les statistiques**.

![Tableau des statistiques](captures/stats.png)

| Colonne | Sens |
|---|---|
| Blocs | Taille totale de la partition, en blocs de 1 Ko |
| Utilisés, % utilisés | Place prise |
| Libres, % libres | Place encore disponible |

Le lien **actualiser** relit les machines. Utilisés et libres ne font pas toujours 100 % : ext2, ext3 et ext4 gardent quelques blocs réservés à root.

Lignes particulières :

- **Injoignable** : la machine n'a pas répondu. Les autres s'affichent quand même.
- **Non monté sur la machine** : la partition est déclarée mais pas montée.
- **Aucun point de montage suivi** : il faut en choisir dans Montages.

## 4. Gérer les machines

Il faut être gestionnaire ou administrateur. La machine doit d'abord être préparée (guide d'installation, étape 3).

![Page Machines avec un message d'erreur](captures/machines.png)

- **Ajouter** : saisir le nom d'hôte et l'adresse IP. L'application refuse une IP mal formée, un nom ou une IP déjà utilisés. Si la machine ne répond pas encore, elle est ajoutée quand même, avec un avertissement.
- **Modifier** : seule l'adresse IP peut changer.
- **Supprimer** : une confirmation est demandée. Les points de montage suivis de cette machine sont retirés aussi.

## 5. Choisir les points de montage

1. Ouvrir **Montages**, sélectionner une machine, puis **Sélectionner**.
2. À droite, les partitions disponibles sur la machine. En choisir une, puis **< Ajouter**.
3. À gauche, celles qui sont suivies. En choisir une, puis **Supprimer** pour arrêter de la suivre (rien n'est effacé sur la machine).

![Points de montage d'une machine](captures/montages.png)

Seuls les types **ext2, ext3, ext4 et vfat** sont proposés. Sans sélection, ou si le point est déjà suivi, il ne se passe rien : c'est voulu.

## 6. Gérer les comptes

Il faut être administrateur.

![Page Utilisateurs](captures/utilisateurs.png)

- **Ajouter** : identifiant (unique), nom affiché, mot de passe (8 caractères au moins) et rôle.
- **Modifier** : nom, rôle et, si besoin, nouveau mot de passe. Laisser le mot de passe vide pour le garder.
- **Supprimer** : une confirmation est demandée.

Trois protections évitent de se bloquer dehors :

- il reste toujours **au moins un administrateur** ;
- on ne peut pas supprimer son propre compte ;
- on ne peut pas se retirer ses propres droits d'administration.

Un changement de rôle ou une suppression s'applique **tout de suite**, même si la personne est connectée.
