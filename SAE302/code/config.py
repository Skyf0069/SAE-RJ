"""Configuration de l'application, lue dans les variables d'environnement.

En production, ces variables sont dans le fichier .env (jamais dans le dépôt).
Voir .env.exemple pour la liste complète.
"""
import os
import secrets
from datetime import timedelta

from dotenv import load_dotenv

BASEDIR = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(BASEDIR, ".env"))


class Config:
    # Base de données : MariaDB en production, SQLite en local par défaut.
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "STATS_DB_URI", "sqlite:///" + os.path.join(BASEDIR, "stats_disque.db"))
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Vérifie que la connexion à MariaDB est encore ouverte avant de s'en servir.
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}

    # Clé qui signe les sessions. Sans STATS_SECRET, une clé est tirée au hasard
    # à chaque démarrage (il faut alors se reconnecter).
    SECRET_KEY = os.environ.get("STATS_SECRET") or secrets.token_hex(32)
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    # La session expire après ce temps sans activité.
    PERMANENT_SESSION_LIFETIME = timedelta(
        minutes=int(os.environ.get("STATS_SESSION_MINUTES", "30")))

    # Collecte : nom du module Python à utiliser dans app/.
    #   collecte_factice : fausses données (développement)
    #   collecte_ssh     : vraie collecte par SSH
    COLLECTE = os.environ.get("STATS_COLLECTE", "collecte_factice")
    SSH_UTILISATEUR = os.environ.get("STATS_SSH_UTILISATEUR", "diskstat")
    SSH_CLE = os.environ.get("STATS_SSH_CLE", os.path.expanduser("~/.ssh/diskstat_key"))
    SSH_HOTES_CONNUS = os.environ.get(
        "STATS_SSH_HOTES_CONNUS", os.path.expanduser("~/.ssh/known_hosts"))
    SSH_DELAI = int(os.environ.get("STATS_SSH_DELAI", "5"))
