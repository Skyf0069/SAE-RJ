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
