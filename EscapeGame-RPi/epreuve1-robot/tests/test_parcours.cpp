// test_parcours.cpp : vérifie la logique du robot sur 20 000 tirages.
//   g++ -DCODES_EXEMPLE -I../robot test_parcours.cpp -o t && ./t
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include "codes.example.h"
static int tirage(int n) { return rand() % n; }
int main() {
  Parcours p(CODES, tirage);
  for (int tour = 0; tour < 20000; tour++) {
    p.reset();
    unsigned long t = 1000;
    for (int i = 0; i < NB_ARRETS; i++) {
      assert(p.arret(i) >= 1 && p.arret(i) <= NB_PAS - 2);
      if (i) assert(p.arret(i) - p.arret(i - 1) >= 2);
    }
    bool vues[NB_ARRETS] = {};
    while (!p.arrive()) {
      if (p.codeAttendu()) {
        assert(p.commande(p.prochainPas(), 0, t) == CODE_ATTENDU);
        assert(!p.code("FAUX"));
        assert(!vues[p.enigme()]); vues[p.enigme()] = true;
        assert(p.code(CODES[p.enigme()]));
        continue;
      }
      char bon = p.prochainPas(), faux = bon == 'H' ? 'B' : 'H';
      if (rand() % 4 == 0) {
        bool obstacle = rand() % 2;
        assert(p.commande(obstacle ? bon : faux, obstacle ? 10 : 0, t) == (obstacle ? OBSTACLE : MAUVAISE_DIRECTION));
        assert(p.commande(bon, 0, t + 9999) == PENALITE);
        t += PENALITE_MS;
      }
      assert(p.commande(bon, 30, t) == AVANCE);
      p.pasFait();
    }
    assert(p.resolus() == NB_ARRETS && p.commande('H', 0, t) == TERMINE);
  }
  puts("OK : 20000 parcours, 4 arrets et 4 enigmes differentes a chaque fois");
}
