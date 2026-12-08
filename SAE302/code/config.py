"""Configuration de l'application : adresse de la base et clé de session."""
import os

BASEDIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    # MariaDB en production (variable STATS_DB_URI), SQLite en local par défaut.
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "STATS_DB_URI", "sqlite:///" + os.path.join(BASEDIR, "stats_disque.db"))
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Clé qui signe les sessions (à mettre en variable d'environnement en production).
    SECRET_KEY = os.environ.get("STATS_SECRET", "dev-a-changer-en-production")
