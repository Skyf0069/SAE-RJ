// parcours.h : la logique de l'épreuve 1, sans rien de propre au robot.
// Le même fichier sert au robot et au simulateur sur PC : ce qui est testé
// sur PC est donc exactement ce qui tourne dans le robot.
#pragma once
#include <string.h>

const int NB_ARRETS = 4;
const int LONGUEUR_CODE = 12;
const int DISTANCE_MINI_CM = 15;           // en dessous : obstacle, le robot refuse
const unsigned long PENALITE_MS = 10000;   // blocage après une erreur de pilotage

// Trajet fixe, un caractère par pas : H(aut), B(as), G(auche), D(roite).
// À garder identique à « chemin » dans relais/config.toml.
const char CHEMIN[] = "HHDDHHGGHHDDHHDH";
const int NB_PAS = sizeof(CHEMIN) - 1;

enum Resultat { AVANCE, MAUVAISE_DIRECTION, OBSTACLE, CODE_ATTENDU, PENALITE, TERMINE };

class Parcours {
public:
  // tirage(n) renvoie un nombre au hasard entre 0 et n-1.
  Parcours(const char (*codes)[LONGUEUR_CODE], int (*tirage)(int))
    : codes_(codes), tirage_(tirage) { reset(); }

  // Remet le robot au départ, avec 4 nouveaux arrêts et un nouvel ordre d'énigmes.
  void reset() {
    pas_ = 0; resolus_ = 0; attente_ = false; bloqueDepuis_ = 0; bloque_ = false;
    // Un arrêt par quart de trajet : jamais au départ, à l'arrivée, ni deux de suite.
    int quart = (NB_PAS - 2) / NB_ARRETS;
    for (int i = 0; i < NB_ARRETS; i++) arrets_[i] = 1 + i * quart + tirage_(quart - 1);
    for (int i = 0; i < NB_ARRETS; i++) ordre_[i] = i;
    for (int i = NB_ARRETS - 1; i > 0; i--) {   // mélange de Fisher-Yates
      int j = tirage_(i + 1), t = ordre_[i];
      ordre_[i] = ordre_[j]; ordre_[j] = t;
    }
  }

  // Ordre reçu de la tablette. AVANCE = les moteurs doivent faire le pas.
  Resultat commande(char direction, int distanceCm, unsigned long maintenant) {
    if (arrive()) return TERMINE;
    if (attente_) return CODE_ATTENDU;
    if (bloque_ && maintenant - bloqueDepuis_ < PENALITE_MS) return PENALITE;
    bloque_ = false;
    if (direction != CHEMIN[pas_]) { bloquer(maintenant); return MAUVAISE_DIRECTION; }
    if (distanceCm > 0 && distanceCm < DISTANCE_MINI_CM) { bloquer(maintenant); return OBSTACLE; }
    return AVANCE;
  }

  // À appeler quand le pas est fini. Renvoie vrai si on vient d'atteindre un arrêt.
  bool pasFait() {
    if (arrive()) return false;
    pas_++;
    attente_ = resolus_ < NB_ARRETS && pas_ == arrets_[resolus_];
    return attente_;
  }

  // Code envoyé par les joueurs : juste, le robot peut repartir.
  bool code(const char *texte) {
    if (!attente_ || strcmp(texte, codes_[enigme()]) != 0) return false;
    resolus_++;
    attente_ = false;
    return true;
  }

  int pas() const { return pas_; }
  int resolus() const { return resolus_; }
  int enigme() const { return ordre_[resolus_ < NB_ARRETS ? resolus_ : NB_ARRETS - 1]; }
  bool codeAttendu() const { return attente_; }
  bool arrive() const { return pas_ >= NB_PAS; }
  bool finAutomatique() const { return resolus_ == NB_ARRETS && !arrive(); }
  char prochainPas() const { return CHEMIN[pas_ < NB_PAS ? pas_ : NB_PAS - 1]; }
  int arret(int i) const { return arrets_[i]; }

private:
  void bloquer(unsigned long maintenant) { bloque_ = true; bloqueDepuis_ = maintenant; }

  const char (*codes_)[LONGUEUR_CODE];
  int (*tirage_)(int);
  int pas_, resolus_, arrets_[NB_ARRETS], ordre_[NB_ARRETS];
  bool attente_, bloque_;
  unsigned long bloqueDepuis_;
};
