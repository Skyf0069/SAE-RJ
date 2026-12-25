// robot.ino : robot de l'épreuve 1 « Le serveur sous-marin » (SAÉ 301, Jarvis).
//
// Carte Arduino IDE : STM32 boards groups > Nucleo-64 > Nucleo L476RG.
// Avant de téléverser : remplir brochage.h et copier codes.example.h en codes.h.
// La logique du jeu est dans parcours.h, les messages dans messages.h.
#include "brochage.h"
#include "codes.h"
#include "messages.h"

int tirage(int n) { return random(n); }
Parcours parcours(CODES, tirage);
char cap = 'H';                 // direction vers laquelle le robot regarde
void ecouterBluetooth();        // propre à chaque carte Bluetooth, plus bas

// ---------- Moteurs ----------
void moteur(int avant, int arriere, int pwm, int vitesse) {
  digitalWrite(avant, vitesse > 0);
  digitalWrite(arriere, vitesse < 0);
  analogWrite(pwm, abs(vitesse));
}

void rouler(int gauche, int droite, unsigned long duree) {
  moteur(MOTEUR_G_AVANT, MOTEUR_G_ARRIERE, MOTEUR_G_VITESSE, gauche ? gauche + CORRECTION_GAUCHE : 0);
  moteur(MOTEUR_D_AVANT, MOTEUR_D_ARRIERE, MOTEUR_D_VITESSE, droite);
  delay(duree);
  moteur(MOTEUR_G_AVANT, MOTEUR_G_ARRIERE, MOTEUR_G_VITESSE, 0);
  moteur(MOTEUR_D_AVANT, MOTEUR_D_ARRIERE, MOTEUR_D_VITESSE, 0);
  delay(150);                   // laisse le robot s'arrêter
}

int angle(char d) { return d == 'H' ? 0 : d == 'D' ? 1 : d == 'B' ? 2 : 3; }

// Tourne vers la direction voulue. Utile aussi avant de mesurer une distance.
void orienter(char direction) {
  int quarts = (angle(direction) - angle(cap) + 4) % 4;
  if (quarts == 3) rouler(-VITESSE, VITESSE, QUART_TOUR_MS);
  else for (int i = 0; i < quarts; i++) rouler(VITESSE, -VITESSE, QUART_TOUR_MS);
  cap = direction;
}

void faireUnPas(char direction) {
  orienter(direction);
  rouler(VITESSE, VITESSE, PAS_MS);
}

// ---------- Détecteur à ultrasons Grove ----------
int distanceCm() {
  pinMode(ULTRASONS, OUTPUT);
  digitalWrite(ULTRASONS, LOW);  delayMicroseconds(2);
  digitalWrite(ULTRASONS, HIGH); delayMicroseconds(10);
  digitalWrite(ULTRASONS, LOW);
  pinMode(ULTRASONS, INPUT);
  unsigned long echo = pulseIn(ULTRASONS, HIGH, 25000);
  return echo / 58;              // 0 = rien devant (pas d'écho)
}

void recevoir(const char *message);

// ---------- Bluetooth, cas 1 : module série (HM-10) ----------
#ifdef BLUETOOTH_SERIE
PortSerie bluetooth(BT_RX, BT_TX);

void envoyer(const char *message) { bluetooth.println(message); }

void demarrerBluetooth() { bluetooth.begin(BT_VITESSE); }

void ecouterBluetooth() {
  static char ligne[24];
  static byte n = 0;
  while (bluetooth.available()) {
    char c = bluetooth.read();
    if (c == '\n' || c == '\r') {
      ligne[n] = 0;
      if (n) recevoir(ligne);
      n = 0;
    } else if (n < sizeof ligne - 1) ligne[n++] = c;
  }
}
#endif

// ---------- Bluetooth, cas 2 : shield ST, serveur GATT à 4 caractéristiques ----------
#ifdef BLUETOOTH_SHIELD
#include <STM32duinoBLE.h>
BLEService service("6a617276-6973-4000-8000-000000000000");
BLEStringCharacteristic cCommande("6a617276-6973-4000-8000-000000000001", BLEWrite, 1);
BLEStringCharacteristic cEtat("6a617276-6973-4000-8000-000000000002", BLERead | BLENotify, 20);
BLEStringCharacteristic cCode("6a617276-6973-4000-8000-000000000003", BLEWrite, LONGUEUR_CODE);
BLEByteCharacteristic cReset("6a617276-6973-4000-8000-000000000004", BLEWrite);

void envoyer(const char *message) { cEtat.writeValue(message); BLE.poll(); delay(30); }

void demarrerBluetooth() {
  while (!BLE.begin()) { Serial.println("Shield Bluetooth absent"); delay(1000); }
  BLE.setLocalName("JARVIS-ROBOT");
  BLE.setAdvertisedService(service);
  service.addCharacteristic(cCommande);
  service.addCharacteristic(cEtat);
  service.addCharacteristic(cCode);
  service.addCharacteristic(cReset);
  BLE.addService(service);
  BLE.advertise();
}

void ecouterBluetooth() {
  BLE.poll();
  if (cCommande.written()) recevoir(("C:" + cCommande.value()).c_str());
  if (cCode.written()) recevoir(("K:" + cCode.value()).c_str());
  if (cReset.written()) recevoir(cReset.value() ? "R" : "?");
}
#endif

// ---------- Programme ----------
void recevoir(const char *message) {
  Serial.print("<- "); Serial.println(message);
  // Avant un pas autorisé, le robot se tourne : le capteur regarde alors le bon côté.
  bool bonPas = message[0] == 'C' && !parcours.codeAttendu() && message[2] == parcours.prochainPas();
  if (bonPas) orienter(message[2]);
  traiter(message, parcours, bonPas ? distanceCm() : 0, millis(), faireUnPas, envoyer);
  if (message[0] == 'R') cap = 'H';   // on repose le robot au départ, tourné vers le haut
}

void setup() {
  Serial.begin(115200);
  const int sorties[] = { MOTEUR_G_AVANT, MOTEUR_G_ARRIERE, MOTEUR_G_VITESSE,
                          MOTEUR_D_AVANT, MOTEUR_D_ARRIERE, MOTEUR_D_VITESSE };
  for (int broche : sorties) pinMode(broche, OUTPUT);
  randomSeed(analogRead(A0) ^ micros());
  parcours.reset();
  demarrerBluetooth();
  envoyerEtat(parcours, envoyer);
}

void loop() { ecouterBluetooth(); }
