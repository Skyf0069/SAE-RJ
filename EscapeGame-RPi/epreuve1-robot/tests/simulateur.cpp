// simulateur.cpp : le « cerveau » du robot sur PC, sans moteurs ni Bluetooth.
// Lit les messages sur l'entrée standard, répond sur la sortie standard.
//   g++ -I../robot -I. simulateur.cpp -o simulateur && ./simulateur
// Message en plus, pour les essais : D:12 = un obstacle est à 12 cm (0 = rien).
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <string>
#include <thread>
#ifdef CODES_EXEMPLE
#include "codes.example.h"
#else
#include "codes.h"
#endif
#include "messages.h"

static int dureePas = 300;
static int tirage(int n) { return rand() % n; }
static void envoyer(const char *m) { std::cout << m << std::endl; }
static void faireUnPas(char) { std::this_thread::sleep_for(std::chrono::milliseconds(dureePas)); }

int main(int argc, char **argv) {
  if (argc > 1) dureePas = atoi(argv[1]);
  srand(argc > 2 ? atoi(argv[2]) : time(nullptr));
  Parcours p(CODES, tirage);
  auto debut = std::chrono::steady_clock::now();
  int distance = 0;
  envoyerEtat(p, envoyer);
  for (std::string l; std::getline(std::cin, l);) {
    if (l.rfind("D:", 0) == 0) { distance = atoi(l.c_str() + 2); continue; }
    unsigned long ms = std::chrono::duration_cast<std::chrono::milliseconds>(
        std::chrono::steady_clock::now() - debut).count();
    traiter(l.c_str(), p, distance, ms, faireUnPas, envoyer);
  }
}
