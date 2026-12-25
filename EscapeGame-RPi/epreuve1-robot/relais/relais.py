"""Relais de l'épreuve 1 : page de la tablette <-> robot en Bluetooth <-> suivi Jarvis.

    python relais.py                 lance le relais (config.toml)
    python relais.py --chercher      liste les appareils Bluetooth autour
"""
import argparse
import asyncio
import json
import pathlib
import threading
import time
import tomllib
import urllib.request

from flask import Flask, abort, jsonify, render_template, request

from lien import Bluetooth, Simulateur

ICI = pathlib.Path(__file__).resolve().parent
DEPLACEMENTS = {"H": (0, 1), "B": (0, -1), "G": (-1, 0), "D": (1, 0)}


class Suivi:
    """Envoie les événements au serveur Jarvis, sans jamais bloquer le jeu."""

    def __init__(self, reglages):
        self.adresse = reglages.get("adresse", "").rstrip("/")
        self.cle = reglages.get("cle", "")

    def appeler(self, chemin, donnees=None):
        if not self.adresse:
            return None
        demande = urllib.request.Request(
            self.adresse + chemin,
            data=json.dumps(donnees).encode() if donnees else None,
            headers={"Content-Type": "application/json", "X-Jarvis-Cle": self.cle})
        try:
            with urllib.request.urlopen(demande, timeout=2) as reponse:
                return json.load(reponse)
        except (OSError, ValueError) as erreur:
            print("Suivi Jarvis :", erreur, flush=True)
            return None

    def evenement(self, type_, message, **plus):
        donnees = {"epreuve": 1, "type": type_, "message": message, "source": "relais-ble", **plus}
        threading.Thread(target=self.appeler, args=("/api/evenement", donnees), daemon=True).start()


class Relais:
    """Garde l'état du robot, traduit ses messages et prévient le suivi."""

    def __init__(self, config, lien=None):
        self.config = config
        self.suivi = Suivi(config.get("suivi", {}))
        self.connecte = False
        self.partie = None          # statut donné par Jarvis (None = suivi injoignable)
        self.debut_envoye = False
        self.a_remettre = False     # reset demandé pendant que le robot était déconnecté
        self.remettre_a_zero()
        r = config["robot"]
        if lien:
            self.lien = lien(self.recu, self.connexion)
        elif r["lien"] == "simulateur":
            self.lien = Simulateur([str((ICI / r["simulateur"]).resolve())], self.recu, self.connexion)
        else:
            self.lien = Bluetooth(r["adresse"], self.recu, self.connexion)
        self.boucle = asyncio.new_event_loop()

    def remettre_a_zero(self):
        self.pas, self.arret, self.enigme = 0, 0, None
        self.arrive, self.message, self.alerte = False, "Robot au départ.", False
        self.bloque_jusqua = 0.0
        self.ordre_envoye = 0.0     # heure du dernier ordre resté sans réponse
        self.debut_envoye = False

    # --- Messages du robot -------------------------------------------------
    def connexion(self, etat):
        self.connecte = etat
        if etat and self.a_remettre:
            self.envoyer("R")
            self.a_remettre = False

    def recu(self, message):
        print("robot ->", message, flush=True)
        _, genre, *valeurs = message.split(":") + [""]
        self.alerte = False
        self.ordre_envoye = 0.0
        if genre == "PRET":
            self.remettre_a_zero()
        elif genre == "PAS":
            self.pas, self.enigme = int(valeurs[0]), None
            self.message = "Le robot avance."
        elif genre == "ARRET":
            self.arret, self.enigme = int(valeurs[0]), int(valeurs[1]) - 1
            self.message = f"Arrêt {self.arret} sur 4 : le robot attend un code."
        elif genre == "CODE" and valeurs[0] == "OK":
            self.enigme = None
            self.message = ("Dernier code accepté : le robot rejoint le serveur."
                            if self.arret == 4 else "Code accepté : le robot peut repartir.")
            self.suivi.evenement("progression", f"Arrêt {self.arret} résolu", etape=self.arret, total=4)
        elif genre == "CODE":
            self.alerte, self.message = True, "Code refusé par le robot."
            self.suivi.evenement("erreur", f"Code faux à l'arrêt {self.arret}")
        elif genre == "ALERTE":
            self.alerte, self.bloque_jusqua = True, time.monotonic() + 10
            obstacle = valeurs[0] != "0"
            self.message = ("L'IA détecte une anomalie : obstacle devant le robot." if obstacle
                            else "L'IA détecte une anomalie : ce passage est fermé.")
            self.suivi.evenement("erreur", f"Obstacle à {valeurs[0]} cm" if obstacle else "Mauvaise direction")
        elif genre == "BLOQUE":
            self.alerte, self.message = True, "Commandes bloquées par l'IA : patientez."
        elif genre == "ARRIVE" and not self.arrive:
            self.arrive, self.enigme, self.pas = True, None, len(self.config["robot"]["chemin"])
            self.message = "ARRIVÉ : le serveur sous-marin est atteint."
            self.suivi.evenement("reussite", "ARRIVÉ")

    # --- Ordres vers le robot ----------------------------------------------
    def envoyer(self, message):
        """Envoie un message au robot. Renvoie faux s'il n'est pas connecté."""
        futur = asyncio.run_coroutine_threadsafe(self.lien.envoyer(message), self.boucle)
        if threading.current_thread() is self.fil:
            return True             # appelé depuis la boucle : on ne peut pas attendre ici
        try:
            futur.result(timeout=3)
            return True
        except Exception as erreur:
            print("Envoi impossible :", erreur or type(erreur).__name__, flush=True)
            return False

    def occupe(self):
        """Vrai pendant que le robot bouge : un appui de trop serait compté comme une erreur."""
        return time.monotonic() - self.ordre_envoye < 8

    def avancer(self, direction):
        if self.occupe():
            return True             # appui ignoré, sans message
        self.ordre_envoye = time.monotonic()
        return self.envoyer("C:" + direction)

    def jeu_ouvert(self):
        """Les commandes marchent pendant une partie, ou si le suivi est en panne."""
        return self.partie in (None, "en_cours")

    def etat(self):
        x = y = 0
        for direction in self.config["robot"]["chemin"][:self.pas]:
            x, y = x + DEPLACEMENTS[direction][0], y + DEPLACEMENTS[direction][1]
        enigme = None
        if self.enigme is not None and self.enigme < len(self.config["enigmes"]):
            e = self.config["enigmes"][self.enigme]
            enigme = {"titre": e["titre"], "texte": e["texte"]}
        return {
            "connecte": self.connecte, "ouvert": self.jeu_ouvert(), "partie": self.partie,
            "x": x, "y": y, "pas": self.pas, "arret": self.arret, "enigme": enigme,
            "arrive": self.arrive, "message": self.message, "alerte": self.alerte,
            "occupe": self.occupe(),
            "bloque_s": max(0, round(self.bloque_jusqua - time.monotonic())),
        }

    # --- Fils d'exécution --------------------------------------------------
    def demarrer(self):
        def boucle():
            asyncio.set_event_loop(self.boucle)
            self.boucle.run_until_complete(self.lien.tourner())
        self.fil = threading.Thread(target=boucle, daemon=True)
        self.fil.start()
        if self.suivi.adresse:
            threading.Thread(target=self.surveiller_reset, daemon=True).start()

    def surveiller_reset(self):
        """Quand l'admin fait un RESET (ou lance une partie), le robot repart du début."""
        dernier = None
        while True:
            etat = self.suivi.appeler("/api/etat")
            self.partie = etat["statut"] if etat else None
            if etat:
                if dernier is not None and etat["reset_numero"] != dernier:
                    self.remettre_a_zero()
                    self.a_remettre = not self.envoyer("R")
                dernier = etat["reset_numero"]
                if etat["statut"] == "en_cours" and not self.debut_envoye:
                    self.debut_envoye = True
                    self.suivi.evenement("debut", "Robot au départ")
            time.sleep(2)


def creer_app(relais):
    app = Flask(__name__, template_folder="page", static_folder="page/fichiers", static_url_path="/fichiers")
    autorisees = relais.config["serveur"].get("ip_autorisees") or []

    @app.before_request
    def reserver_a_la_tablette():
        if autorisees and request.remote_addr not in [*autorisees, "127.0.0.1"]:
            abort(403)

    @app.after_request
    def entetes(reponse):
        reponse.headers["Content-Security-Policy"] = "default-src 'self'; frame-ancestors 'none'"
        reponse.headers["Cache-Control"] = "no-store"
        return reponse

    @app.get("/")
    def page():
        chemin = relais.config["robot"]["chemin"]
        points, x, y = [(0, 0)], 0, 0
        for d in chemin:
            x, y = x + DEPLACEMENTS[d][0], y + DEPLACEMENTS[d][1]
            points.append((x, y))
        return render_template("tablette.html", points=points,
                               xmin=min(p[0] for p in points), xmax=max(p[0] for p in points),
                               ymin=min(p[1] for p in points), ymax=max(p[1] for p in points))

    @app.get("/etat")
    def etat():
        return jsonify(relais.etat())

    def refuser(message):
        return jsonify(ok=False, message=message), 409

    @app.post("/commande")
    def commande():
        direction = str((request.get_json(silent=True) or {}).get("direction", ""))
        if direction not in DEPLACEMENTS:
            abort(400)
        if not relais.jeu_ouvert():
            return refuser("La partie n'est pas en cours.")
        return jsonify(ok=True) if relais.avancer(direction) else refuser("Robot non connecté.")

    @app.post("/code")
    def code():
        texte = str((request.get_json(silent=True) or {}).get("code", "")).strip().upper()
        if not texte.isascii() or not texte.isalnum() or len(texte) > 11:
            return refuser("Un code contient seulement des lettres et des chiffres (11 au plus).")
        if not relais.jeu_ouvert():
            return refuser("La partie n'est pas en cours.")
        return jsonify(ok=True) if relais.envoyer("K:" + texte) else refuser("Robot non connecté.")

    return app


async def chercher():
    from bleak import BleakScanner
    print("Recherche pendant 8 secondes...")
    for appareil, annonce in (await BleakScanner.discover(8, return_adv=True)).values():
        print(f"{appareil.address}  {annonce.rssi:4} dBm  {appareil.name or '(sans nom)'}")


def main():
    options = argparse.ArgumentParser(description="Relais Bluetooth de l'épreuve 1")
    options.add_argument("--config", default=str(ICI / "config.toml"))
    options.add_argument("--chercher", action="store_true", help="liste les appareils Bluetooth")
    choix = options.parse_args()
    if choix.chercher:
        asyncio.run(chercher())
        return
    with open(choix.config, "rb") as fichier:
        config = tomllib.load(fichier)
    relais = Relais(config)
    relais.demarrer()
    from waitress import serve
    print(f"Page de la tablette : http://192.168.1.254:{config['serveur']['port']}/", flush=True)
    serve(creer_app(relais), host="0.0.0.0", port=config["serveur"]["port"], threads=4)


if __name__ == "__main__":
    main()
