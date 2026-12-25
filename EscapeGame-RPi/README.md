# 📡 Escape Game · code pour le RPi (dossier partagé Rayane ↔ Jonathan)

> **SAÉ 301 Escape Game « Jarvis »** (projet du groupe HUBJ-R). Ce dossier n'est **pas** la SAÉ 3.02 : il sert juste d'**échange** pour le code qui doit tourner sur le **RPi n°1 de Jonathan**, que Rayane utilise pour son épreuve.

## À quoi sert ce dossier

Rayane se sert du **Raspberry Pi n°1 de Jonathan** pour l'Escape Game (relais BLE de l'épreuve 1, point d'accès Wi-Fi, serveur Jarvis). Comme c'est le RPi de Jonathan, **tout code destiné au RPi est déposé ici**. Ensuite **Jonathan l'importe lui-même** sur le RPi et dans son dépôt IUT. Rayane ne pousse pas sur le RPi directement.

## Règles (pour Rayane et son IA)

- Mettre ici **le code destiné au RPi** : un sous-dossier clair par morceau (ex. `relais-ble/`).
- À côté du code, une **courte note** (README ou en-tête) qui dit : **ce que ça fait**, **où ça va sur le RPi** (chemin), **comment le lancer**, et les **dépendances** (paquets à installer).
- **Aucun secret** ici (clés, mots de passe, profils VPN).
- Commits préfixés **`R - `** (convention du dépôt SAE-RJ).
- C'est un dossier d'**échange** : Jonathan récupère le code de son côté, il ne développe pas l'Escape Game ici.

## Contact / intégration

Une fois le code déposé, le signaler à Jonathan (il l'importe sur le RPi et le teste). Les détails de l'épreuve et de l'intégration sont côté Jonathan (dépôt IUT, `SAE/SAE301 - Escape Game/`).

---

## Déjà déposé (Jonathan, 25/12/2026) · `epreuve1-robot/`

**Rayane** : j'ai écrit une base complète pour ton épreuve pendant les vacances, pour pouvoir tester le jeu en entier. C'est ton épreuve : garde, change ou remplace. Tout est expliqué dans [`epreuve1-robot/README.md`](epreuve1-robot/README.md) : programme de la carte, relais Bluetooth, page de la tablette et robot simulé pour jouer sans matériel.

J'ai besoin de 4 réponses de ta part (écris-les ici, dessous) :

| N° | Question | Réponse de Rayane |
|---|---|---|
| E1 | Quelle carte Bluetooth y a-t-il sur le robot : petit module série **HM-10**, ou shield **ST X-NUCLEO** ? Avec un HM-10, nos 4 caractéristiques GATT sont impossibles : il n'en a qu'une | |
| E2 | Peux-tu relever les numéros de broches (moteurs, capteur, Bluetooth) et remplir `robot/brochage.h` ? Le programme `test-broches` aide à vérifier, **roues en l'air** | |
| E3 | Quelle place as-tu pour le trajet ? J'ai mis 16 pas (`CHEMIN` dans `parcours.h`) | |
| E4 | D'accord pour que tes 4 codes, dans un ordre inconnu, forment le mot de passe du Wi-Fi ? | |

**Attention** : ce dépôt est **public**. Les vrais codes et les vraies énigmes n'y sont pas et ne doivent jamais y être (les 1A pourraient les lire). Demande-les à Jonathan directement.
