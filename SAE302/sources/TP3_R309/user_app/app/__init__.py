from flask import Flask
from app.routes import blueprints  # Importer la liste des blueprints


def create_app():
    app = Flask(__name__)

    # Enregistrer tous les blueprints
    for blueprint in blueprints:
        app.register_blueprint(blueprint)

    return app
