// messages.h : ce que le robot et le relais se disent (textes de 20 octets au plus).
//
// Relais -> robot                  Robot -> relais
//   C:H   avancer (H, B, G ou D)     E:PRET          au départ
//   K:123 code tapé                  E:PAS:5         5 pas faits
//   R     reset                      E:ARRET:2:3     arrêt n° 2, énigme n° 3
//   ?     redonne l'état             E:CODE:OK / E:CODE:NON
//                                    E:ALERTE:12     obstacle à 12 cm (0 = mauvaise direction)
//                                    E:BLOQUE        pénalité en cours
//                                    E:ARRIVE        fin du trajet
#pragma once
#include <stdio.h>
#include "parcours.h"

typedef void (*Envoi)(const char *);

inline void envoyerEtat(const Parcours &p, Envoi envoi) {
  char m[20];
  if (p.arrive()) { envoi("E:ARRIVE"); return; }
  if (p.pas() == 0) { envoi("E:PRET"); return; }
  snprintf(m, sizeof m, "E:PAS:%d", p.pas());
  envoi(m);
  if (p.codeAttendu()) {
    snprintf(m, sizeof m, "E:ARRET:%d:%d", p.resolus() + 1, p.enigme() + 1);
    envoi(m);
  }
}

// Traite un message. faireUnPas(direction) bouge vraiment le robot.
inline void traiter(const char *m, Parcours &p, int distanceCm, unsigned long maintenant,
                    void (*faireUnPas)(char), Envoi envoi) {
  if (m[0] == '?') { envoyerEtat(p, envoi); return; }
  if (m[0] == 'R') { p.reset(); envoyerEtat(p, envoi); return; }
  if (m[0] == 'K' && m[1] == ':') {
    bool juste = p.code(m + 2);
    envoi(juste ? "E:CODE:OK" : "E:CODE:NON");
    // Après le 4e code, le robot va seul jusqu'au serveur.
    while (juste && p.finAutomatique()) {
      faireUnPas(p.prochainPas());
      p.pasFait();
      envoyerEtat(p, envoi);
    }
    return;
  }
  if (m[0] != 'C' || m[1] != ':') return;
  char a[20];
  switch (p.commande(m[2], distanceCm, maintenant)) {
    case AVANCE:
      faireUnPas(m[2]);
      p.pasFait();
      envoyerEtat(p, envoi);
      break;
    case MAUVAISE_DIRECTION: envoi("E:ALERTE:0"); break;
    case OBSTACLE: snprintf(a, sizeof a, "E:ALERTE:%d", distanceCm); envoi(a); break;
    case PENALITE: envoi("E:BLOQUE"); break;
    default: envoyerEtat(p, envoi);
  }
}
