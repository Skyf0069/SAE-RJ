# 📄 Rapports de session (double suivi)

> En plus du **`SUIVI.md`** (journal court et chronologique), on produit un **rapport de session détaillé** à chaque fin de session.

## Quand et quoi

- **Déclencheur** : quand Jonathan (ou Rayane) dit **« Fin de session »**, son IA génère un rapport **de ce qui s'est passé pendant la session** (la partie pas encore couverte par un rapport précédent).
- **Contenu** : plus précis que le SUIVI → résumé, **déroulé détaillé** (narratif, étape par étape), **problèmes et solutions**, **commandes clés expliquées**, état et prochaines étapes.
- **Les deux côtés le font** : Jonathan (web/base) et Rayane (collecte/VM), chacun pour sa session.

## Forme (thème AMeTICE, à reprendre des deux côtés)

- Gabarit : [`modele-rapport-session.html`](modele-rapport-session.html) + feuille [`theme-ametice.css`](theme-ametice.css) **collée dans le `<style>`** du HTML (fichier autonome).
- Couleurs AMeTICE : bleu marine **`#1b2a59`** (barre du haut), accent **doré `#cbb359`** (soulignés de titres), fond gris clair **`#f4f6f8`**, cartes blanches. Police système.
- **PDF** : convertir le HTML en PDF (Chromium `--print-to-pdf`, ou Playwright `page.pdf({printBackground:true, format:'A4'})`).

## Nommage et rangement

- Nom : `rapport-session-AAAA-MM-JJ_HHhMM-<J|R>.pdf` (date + heure de création, `J` pour Jonathan, `R` pour Rayane).
- On garde le **HTML** et le **PDF** dans ce dossier. Comme ça, à la fin du projet, on a tout l'historique détaillé pour le rapport final.
