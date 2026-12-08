"""Pages de gestion des utilisateurs (en cours de construction)."""
from flask import Blueprint, render_template

bp = Blueprint("utilisateurs", __name__, url_prefix="/utilisateurs")


@bp.route("/")
def index():
    """Affiche la page Utilisateurs (contenu à venir)."""
    return render_template("placeholder.html", titre="Utilisateurs")
