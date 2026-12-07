"""Configuration de l'application (comme au TP3 de R309)."""
import os

BASEDIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    # Base SQLite pour l'instant (SQLite ou MariaDB : question Q27 au prof).
    # Pour MariaDB, il suffira de changer cette ligne (le code Python ne bouge pas).
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "STATS_DB_URI", "sqlite:///" + os.path.join(BASEDIR, "stats_disque.db"))
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Clé de session : jamais en dur en production (variable d'environnement).
    SECRET_KEY = os.environ.get("STATS_SECRET", "dev-a-changer-en-production")
