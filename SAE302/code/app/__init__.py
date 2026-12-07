"""Initialisation de l'application et de l'accès à la base (comme au TP3)."""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

from config import Config

db = SQLAlchemy()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    # Import ici pour éviter les imports circulaires (les modèles importent db).
    from app import models  # noqa: F401

    # On branche un module (blueprint) par domaine, comme au TP3.
    from app.accueil import blueprints as bp_accueil
    from app.auth import blueprints as bp_auth
    from app.serveurs import blueprints as bp_serveurs
    from app.montages import blueprints as bp_montages
    from app.stats import blueprints as bp_stats
    from app.utilisateurs import blueprints as bp_utilisateurs
    for bp in (bp_accueil + bp_auth + bp_serveurs + bp_montages
               + bp_stats + bp_utilisateurs):
        app.register_blueprint(bp)

    # Squelette : on crée les tables si besoin pour que l'appli tourne en local.
    # (Plus tard, Rayane fera un vrai script d'installation, tâche R5.)
    with app.app_context():
        db.create_all()

    return app
