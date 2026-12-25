"""Prépare une application de test : base vide en mémoire et fausse collecte."""
import os
import re
import sys
from functools import partial

import pytest
from sqlalchemy.pool import StaticPool

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app  # noqa: E402
from app.auth import blocage  # noqa: E402
from app.models import Serveur, Utilisateur, utilisateur  # noqa: E402
from config import Config  # noqa: E402

MDP = "motdepasse-test"

# Hachage rapide, seulement pour les tests (en vrai : scrypt, volontairement lent).
utilisateur.generate_password_hash = partial(
    utilisateur.generate_password_hash, method="pbkdf2:sha256:1")


class ConfigTest(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite://"
    SQLALCHEMY_ENGINE_OPTIONS = {
        "poolclass": StaticPool, "connect_args": {"check_same_thread": False}}
    SECRET_KEY = "test"
    COLLECTE = "collecte_factice"


@pytest.fixture
def app():
    blocage._echecs.clear()
    application = create_app(ConfigTest)
    with application.app_context():
        for identifiant, role in (("util", 1), ("gest", 2), ("admin", 3)):
            Utilisateur.ajoute(identifiant, identifiant.capitalize(), MDP, role)
        Serveur.ajoute("srv1", "10.0.0.1")
    return application


class Navigateur:
    """Client de test qui remplit le jeton des formulaires, comme un navigateur."""

    def __init__(self, app):
        self.client = app.test_client()

    def get(self, url, **k):
        return self.client.get(url, **k)

    def jeton(self):
        # /connexion/ redirige quand on est connecté : on lit alors la session.
        self.client.get("/connexion/")
        with self.client.session_transaction() as s:
            return s.setdefault("jeton", "jeton-test")

    def post(self, url, suivre=True, **donnees):
        donnees.setdefault("jeton", self.jeton())
        return self.client.post(url, data=donnees, follow_redirects=suivre)

    def connecter(self, identifiant, mdp=MDP):
        return self.post("/connexion/", identifiant=identifiant, mot_de_passe=mdp)


@pytest.fixture
def anonyme(app):
    return Navigateur(app)


@pytest.fixture
def util(app):
    n = Navigateur(app)
    n.connecter("util")
    return n


@pytest.fixture
def gest(app):
    n = Navigateur(app)
    n.connecter("gest")
    return n


@pytest.fixture
def admin(app):
    n = Navigateur(app)
    n.connecter("admin")
    return n


def texte(reponse):
    """Texte de la page, sans balises ni entités pour comparer simplement."""
    import html
    return html.unescape(re.sub(r"[ \t\r\n]+", " ", re.sub(r"<[^>]+>", " ", reponse.get_data(as_text=True))))
