# Épreuve 1 · Le serveur sous-marin (robot)

> Base de travail pour Rayane : c'est son épreuve, il garde, change ou remplace ce qu'il veut.

```
Tablette (Firefox) ──Wi-Fi──► relais.py (RPi n°1, port 8001) ──Bluetooth──► Robot (Nucleo L476RG)
                                   └──► suivi Jarvis (/api/evenement)
```

## Le jeu

- Trajet fixe de **16 pas** (`CHEMIN` dans `robot/parcours.h`), à refaire selon la salle.
- À chaque RESET, le robot tire au hasard **4 arrêts** et l'ordre des 4 énigmes.
- À un arrêt, il ne repart qu'avec le bon code. **C'est le robot qui vérifie** : la réponse n'est jamais dans la page.
- Mauvaise direction, ou obstacle à moins de 15 cm : 10 secondes de blocage et une erreur dans le suivi.
- Après le 4e code, il finit seul le trajet et envoie `ARRIVE` : le mur 1 est posé.

## Les fichiers

| Fichier | Rôle |
|---|---|
| `robot/robot.ino` | Programme de la carte : moteurs, capteur, Bluetooth |
| `robot/parcours.h` | Règles du jeu, sans rien de matériel (testé sur PC) |
| `robot/messages.h` | Messages échangés |
| `robot/brochage.h` | **À remplir** : numéros des broches |
| `robot/ble_spi_conf.h` | Réglage du shield Bluetooth ST (seulement avec ce shield) |
| `robot/codes.example.h` | Modèle des codes ; les vrais sont donnés par Jonathan en privé, à copier en `robot/codes.h` |
| `test-broches/` | Petit programme pour vérifier les broches une par une |
| `relais/` | Relais Python et page de la tablette |
| `tests/` | Robot simulé et tests |

## Question importante : quelle carte Bluetooth ?

J'avais prévu un serveur GATT avec 4 caractéristiques (Commande, État, Code, Reset), demandé par M. Février. La page du robot martien parle d'un module **de type HM-10**. Or un HM-10 a **une seule** caractéristique série (`FFE1`) : on ne peut pas y créer les nôtres.

J'ai donc préparé les deux cas, avec les mêmes messages :

| Carte | Choix dans `brochage.h` | Ce qu'on peut montrer |
|---|---|---|
| Module HM-10 | `BLUETOOTH_SERIE` | Texte sur `FFE1` : `C:H`, `K:CODE1`, `R`… |
| Shield ST X-NUCLEO-IDB05 | `BLUETOOTH_SHIELD` | Vrai serveur GATT à 4 caractéristiques |

Le relais reconnaît tout seul la carte utilisée.

## Mettre le programme dans le robot

1. Arduino IDE, paquet **STM32 MCU based boards** ; carte *Nucleo-64*, modèle *Nucleo L476RG* (et la bibliothèque **STM32duinoBLE** avec le shield).
2. Cavalier d'alimentation de la carte : **U5V** pour programmer par USB, **E5V** pour rouler sur batterie.
3. Remplir `brochage.h`, puis lancer `test-broches` **roues en l'air**.
4. Copier `codes.h` (donné en privé) dans `robot/`, téléverser `robot.ino`.
5. Régler la durée d'un pas et d'un quart de tour, avec la batterie chargée (environ 2 h de charge).

Source pour le robot : [documentation STM32python du Donutbot](https://stm32python.gitlab.io/fr/docs/Micropython/vittascience/donutbot_nucleo_l476rg/index).

## Les messages (20 octets au plus)

| Vers le robot | Sens | Du robot | Sens |
|---|---|---|---|
| `C:H` `C:B` `C:G` `C:D` | avancer d'un pas | `E:PRET` | au départ |
| `K:CODE1` | essayer un code | `E:PAS:5` | 5 pas faits |
| `R` | revenir au début | `E:ARRET:2:4` | arrêt 2, énigme 4 |
| `?` | redonner l'état | `E:CODE:OK` / `NON` | réponse au code |
| | | `E:ALERTE:12` | obstacle à 12 cm (0 = mauvaise direction) |
| | | `E:BLOQUE` / `E:ARRIVE` | commandes bloquées / fin |

**Le RESET ne ramène pas le robot** : il faut le reposer à la main sur la ligne de départ.

## Tests

```bash
cd "EscapeGame-RPi/epreuve1-robot" && python3 -m pytest tests
```

```bash
cd "EscapeGame-RPi/epreuve1-robot/tests" && g++ -DCODES_EXEMPLE -I ../robot test_parcours.cpp -o /tmp/test_parcours && /tmp/test_parcours
```
