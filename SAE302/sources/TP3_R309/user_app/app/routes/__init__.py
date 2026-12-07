from flask import Blueprint

# importer tous les blueprints dans routes
# (il peut y en avoir d'autres)
from app.routes.user_routes import user_bp

# Créer une liste des blueprints à enregistrer dans l'app.
blueprints = [user_bp]
