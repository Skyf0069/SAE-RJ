// test-broches.ino : à lancer AVANT robot.ino, robot posé sur une cale (roues en l'air).
// Ouvrir le moniteur série (115200 bauds) et taper une lettre :
//   1 à 6 : active une broche moteur pendant 1 s (dans l'ordre de brochage.h)
//   a / r : roule en avant / en arrière      g / d : tourne à gauche / à droite
//   u     : affiche la distance mesurée      b     : envoie « AT » au module Bluetooth
// Un HM-10 répond « OK » (il ne doit être connecté à personne à ce moment-là).
#include "../robot/brochage.h"

const int B[] = { MOTEUR_G_AVANT, MOTEUR_G_ARRIERE, MOTEUR_G_VITESSE,
                  MOTEUR_D_AVANT, MOTEUR_D_ARRIERE, MOTEUR_D_VITESSE };
#ifdef BLUETOOTH_SERIE
PortSerie bluetooth(BT_RX, BT_TX);
#endif

void rouler(int g, int d) {
  digitalWrite(B[0], g > 0); digitalWrite(B[1], g < 0); analogWrite(B[2], abs(g));
  digitalWrite(B[3], d > 0); digitalWrite(B[4], d < 0); analogWrite(B[5], abs(d));
}

void setup() {
  Serial.begin(115200);
  for (int b : B) pinMode(b, OUTPUT);
#ifdef BLUETOOTH_SERIE
  bluetooth.begin(BT_VITESSE);
#endif
  Serial.println("Pret : 1-6, a, r, g, d, u, b");
}

void loop() {
#ifdef BLUETOOTH_SERIE
  while (bluetooth.available()) Serial.write(bluetooth.read());
#endif
  if (!Serial.available()) return;
  char c = Serial.read();
  if (c >= '1' && c <= '6') { digitalWrite(B[c - '1'], HIGH); delay(1000); digitalWrite(B[c - '1'], LOW); }
  if (c == 'a') rouler(VITESSE, VITESSE);
  if (c == 'r') rouler(-VITESSE, -VITESSE);
  if (c == 'g') rouler(-VITESSE, VITESSE);
  if (c == 'd') rouler(VITESSE, -VITESSE);
  if (strchr("argd", c)) { delay(1000); rouler(0, 0); }
  if (c == 'u') {
    pinMode(ULTRASONS, OUTPUT); digitalWrite(ULTRASONS, HIGH); delayMicroseconds(10);
    digitalWrite(ULTRASONS, LOW); pinMode(ULTRASONS, INPUT);
    Serial.print(pulseIn(ULTRASONS, HIGH, 25000) / 58); Serial.println(" cm");
  }
#ifdef BLUETOOTH_SERIE
  if (c == 'b') bluetooth.print("AT");
#endif
}
