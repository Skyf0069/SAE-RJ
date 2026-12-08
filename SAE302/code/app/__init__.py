"""Crée l'application Flask et branche la base de données et les pages."""
from flask import Flask, session, redirect, url_for, request
from flask_sqlalchemy import SQLAlchemy

from config import Config

db = SQLAlchemy()


def create_app(config_class=Config):
    """Construit et renvoie l'application : base de données + modules de pages."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    from app import models  # noqa: F401

    from app.accueil import blueprints as bp_accueil
    from app.auth import blueprints as bp_auth
    from app.serveurs import blueprints as bp_serveurs
    from app.montages import blueprints as bp_montages
    from app.stats import blueprints as bp_stats
    from app.utilisateurs import blueprints as bp_utilisateurs
    for bp in (bp_accueil + bp_auth + bp_serveurs + bp_montages
               + bp_stats + bp_utilisateurs):
        app.register_blueprint(bp)

    @app.before_request
    def exiger_connexion():
        """Redirige vers la connexion si l'utilisateur n'a pas de session."""
        ouvert = ("auth.index", "static")
        if request.endpoint in ouvert or request.endpoint is None:
            return None
        if "utilisateur_id" not in session:
            return redirect(url_for("auth.index"))
        return None

    # Crée les tables si elles n'existent pas encore.
    with app.app_context():
        db.create_all()

    return app
