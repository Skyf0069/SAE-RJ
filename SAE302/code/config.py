"""Configuration de l'application (comme au TP3 de R309)."""
import os

BASEDIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    # Base cible : MariaDB (décidé avec Rayane). En production, définir STATS_DB_URI, ex. :
    #   mariadb+mariadbconnector://linrj:MOT_DE_PASSE@localhost/linrj
    # Pour le développement local du web, SQLite suffit (même code, seule l'adresse change).
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "STATS_DB_URI", "sqlite:///" + os.path.join(BASEDIR, "stats_disque.db"))
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Clé de session : jamais en dur en production (variable d'environnement).
    SECRET_KEY = os.environ.get("STATS_SECRET", "dev-a-changer-en-production")
