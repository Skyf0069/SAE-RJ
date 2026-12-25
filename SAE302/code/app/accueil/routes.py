"""Page d'accueil : message de bienvenue."""
from flask import Blueprint, g, render_template

from app import db
from app.models import MontageSuivi, Role, Serveur

bp = Blueprint("accueil", __name__)


@bp.route("/")
def index():
    """Souhaite la bienvenue et rappelle le rôle de la personne connectée."""
    return render_template(
        "accueil.html",
        role=db.session.get(Role, g.utilisateur.role_id),
        nb_machines=Serveur.query.count(),
        nb_points=MontageSuivi.query.count())
