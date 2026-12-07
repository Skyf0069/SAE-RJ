"""Initialisation de l'application et de l'accès à la base de données."""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

from config import Config

# variable globale d'accès à la base (liée à l'app dans create_app)
db = SQLAlchemy()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    # Import ici (et non en tête de fichier) pour éviter les imports
    # circulaires : les modèles importent db depuis ce module.
    from app.produits import blueprints
    for blueprint in blueprints:
        app.register_blueprint(blueprint)

    return app
