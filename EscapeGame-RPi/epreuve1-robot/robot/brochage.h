// brochage.h : LE SEUL FICHIER À REMPLIR pour adapter le programme au robot.
//
// Où lire les broches : sur https://fr.vittascience.com/l476, poser un bloc du
// tiroir « Donutbot » (moteurs, capteur) et regarder le code généré à droite,
// ou ouvrir le livret fourni avec le kit. Vérifier ensuite avec test-broches.ino.
// Une broche inconnue reste en commentaire : la compilation s'arrête et le dit.
#pragma once

// --- 1. Carte Bluetooth : garder UNE seule ligne ---
#define BLUETOOTH_SERIE      // petit module type HM-10 enfiché sur le robot (VCC, GND, TX, RX)
//#define BLUETOOTH_SHIELD   // shield ST X-NUCLEO-IDB05A1 ou A2 posé sur la Nucleo

// --- 2. Module série : broches de la Nucleo reliées au module ---
//#define BT_RX            // reliée au TX du module
//#define BT_TX            // reliée au RX du module
#define BT_VITESSE 9600    // vitesse d'usine d'un HM-10

// --- 3. Moteurs : deux broches de sens et une broche de vitesse (PWM) par moteur ---
//#define MOTEUR_G_AVANT
//#define MOTEUR_G_ARRIERE
//#define MOTEUR_G_VITESSE
//#define MOTEUR_D_AVANT
//#define MOTEUR_D_ARRIERE
//#define MOTEUR_D_VITESSE

// --- 4. Détecteur à ultrasons Grove : une seule broche (SIG) ---
//#define ULTRASONS

// --- 5. Réglages du mouvement, à mesurer au sol dans la vraie salle ---
#define VITESSE 90           // 0 à 255
#define PAS_MS 700           // durée d'un pas en ligne droite
#define QUART_TOUR_MS 380    // durée d'un quart de tour sur place
#define CORRECTION_GAUCHE 0  // ajouté à la vitesse du moteur gauche si le robot dévie

#if defined(BLUETOOTH_SERIE) && (!defined(BT_RX) || !defined(BT_TX))
#error "brochage.h : indiquer BT_RX et BT_TX (broches du module Bluetooth)"
#endif
#if !defined(MOTEUR_G_AVANT) || !defined(MOTEUR_G_ARRIERE) || !defined(MOTEUR_G_VITESSE) || \
    !defined(MOTEUR_D_AVANT) || !defined(MOTEUR_D_ARRIERE) || !defined(MOTEUR_D_VITESSE)
#error "brochage.h : indiquer les 6 broches des moteurs"
#endif
#ifndef ULTRASONS
#error "brochage.h : indiquer la broche du detecteur a ultrasons"
#endif

// Le port série a changé de nom dans la version 3 du paquet « STM32 boards ».
#if defined(STM32_CORE_VERSION) && STM32_CORE_VERSION >= 0x03000000
typedef Uart PortSerie;
#else
typedef HardwareSerial PortSerie;
#endif
