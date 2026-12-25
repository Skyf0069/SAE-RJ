"""Crée l'application Flask et branche la base de données et les pages."""
from flask import Flask, render_template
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

    from app.auth import droits
    droits.brancher(app)

    from app import installation
    installation.brancher(app)
    with app.app_context():
        installation.initialiser_base()

    @app.template_filter("milliers")
    def milliers(nombre):
        """Écrit 20511272 sous la forme 20 511 272 (plus facile à lire)."""
        return f"{nombre:,}".replace(",", "\u202f")

    @app.errorhandler(400)
    @app.errorhandler(403)
    @app.errorhandler(404)
    @app.errorhandler(500)
    def page_erreur(erreur):
        """Affiche une page claire au lieu de l'erreur brute."""
        code = getattr(erreur, "code", 500)
        if code == 500:
            db.session.rollback()
        return render_template("erreur.html", code=code), code

    @app.after_request
    def entetes_securite(reponse):
        """Interdit l'affichage dans un cadre et les scripts venus d'ailleurs."""
        reponse.headers["X-Frame-Options"] = "DENY"
        reponse.headers["X-Content-Type-Options"] = "nosniff"
        reponse.headers["Content-Security-Policy"] = "default-src 'self'; frame-ancestors 'none'"
        return reponse

    return app
