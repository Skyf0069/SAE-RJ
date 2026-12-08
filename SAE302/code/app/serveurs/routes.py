"""Pages des machines supervisées (en cours de construction)."""
from flask import Blueprint, render_template

bp = Blueprint("serveurs", __name__, url_prefix="/serveurs")


@bp.route("/")
def index():
    """Affiche la page Machines (contenu à venir)."""
    return render_template("placeholder.html", titre="Machines")
