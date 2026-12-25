"""Joue une partie complète : page de la tablette -> relais -> simulateur du robot.

    cd epreuves/1-robot-ble && python -m pytest tests
"""
import pathlib
import subprocess
import sys
import time
import tomllib

import pytest

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "relais"))

from lien import Bluetooth, Simulateur  # noqa: E402
from relais import Relais, creer_app  # noqa: E402

CODES = ["CODE1", "CODE2", "CODE3", "CODE4"]     # ceux de codes.example.h
CONFIG = tomllib.loads((ICI.parent / "relais" / "config.example.toml").read_text(encoding="utf-8"))
CONFIG["suivi"] = {"adresse": "", "cle": ""}


@pytest.fixture(scope="session")
def programme(tmp_path_factory):
    sortie = tmp_path_factory.mktemp("sim") / "simulateur"
    subprocess.run(["g++", "-DCODES_EXEMPLE", "-I", str(ICI.parent / "robot"),
                    str(ICI / "simulateur.cpp"), "-o", str(sortie)], check=True)
    return str(sortie)


@pytest.fixture
def jeu(programme):
    r = Relais(CONFIG, lambda recu, etat: Simulateur([programme, "5"], recu, etat))
    r.evenements = []
    r.suivi.evenement = lambda type_, message, **plus: r.evenements.append((type_, message))
    r.demarrer()
    attendre(lambda: r.connecte and r.message == "Robot au départ.")
    yield r, creer_app(r).test_client()
    r.lien.processus.terminate()


def attendre(condition, delai=3):
    fin = time.monotonic() + delai
    while not condition():
        assert time.monotonic() < fin, "le robot n'a pas répondu"
        time.sleep(0.005)


def avancer(r, client, direction):
    client.post("/commande", json={"direction": direction})
    attendre(lambda: not r.occupe())


def test_chemin_identique_dans_le_robot_et_le_relais():
    texte = (ICI.parent / "robot" / "parcours.h").read_text(encoding="utf-8")
    assert f'CHEMIN[] = "{CONFIG["robot"]["chemin"]}"' in texte


def test_partie_complete(jeu):
    r, client = jeu
    vues = []
    while not r.arrive:
        etat = client.get("/etat").get_json()
        if etat["enigme"]:
            numero = int(etat["enigme"]["titre"].split()[-1])
            vues.append(numero)
            client.post("/code", json={"code": CODES[numero - 1].lower()})
            attendre(lambda: r.enigme is None)
            if len(vues) == 4:
                attendre(lambda: r.arrive)
        else:
            avancer(r, client, CONFIG["robot"]["chemin"][r.pas])
    assert sorted(vues) == [1, 2, 3, 4]
    assert [e[0] for e in r.evenements] == ["progression"] * 4 + ["reussite"]
    assert client.get("/etat").get_json()["arrive"] is True


def test_mauvaise_direction_puis_blocage(jeu):
    r, client = jeu
    avancer(r, client, "B")
    assert "anomalie" in r.message and r.evenements == [("erreur", "Mauvaise direction")]
    avancer(r, client, "H")
    assert "bloquées" in r.message and r.pas == 0


def test_obstacle(jeu):
    r, client = jeu
    r.envoyer("D:9")
    avancer(r, client, "H")
    assert r.evenements == [("erreur", "Obstacle à 9 cm")] and r.pas == 0


def test_reset(jeu):
    r, client = jeu
    avancer(r, client, "H")
    assert r.pas == 1
    r.envoyer("R")
    attendre(lambda: r.pas == 0)


def test_code_refuse_sans_toucher_au_robot(jeu):
    r, client = jeu
    for code in ("", "A B", "x" * 12, "a\nR", "é"):
        assert client.post("/code", json={"code": code}).status_code == 409


def test_commandes_fermees_hors_partie(jeu):
    r, client = jeu
    r.partie = "attente"
    assert client.post("/commande", json={"direction": "H"}).status_code == 409


def test_les_reponses_ne_sont_pas_dans_la_page(jeu):
    r, client = jeu
    contenu = client.get("/").get_data(as_text=True) + client.get("/etat").get_data(as_text=True)
    assert not any(code in contenu for code in CODES)


def test_page_reservee_a_la_tablette(jeu):
    r, client = jeu
    r.config = {**CONFIG, "serveur": {"port": 1, "ip_autorisees": ["192.168.1.20"]}}
    app = creer_app(r).test_client()
    assert app.get("/", environ_base={"REMOTE_ADDR": "192.168.1.55"}).status_code == 403
    assert app.get("/", environ_base={"REMOTE_ADDR": "192.168.1.20"}).status_code == 200


def test_message_bluetooth_recu_en_morceaux():
    recus = []
    b = Bluetooth("", recus.append, None)
    for morceau in (b"E:PAS", b":3\r\nE:ARR", b"ET:1:2\r\n"):
        b._notification(None, morceau)
    assert recus == ["E:PAS:3", "E:ARRET:1:2"]
