"""Pages des points de montage (en cours de construction)."""
from flask import Blueprint, render_template

bp = Blueprint("montages", __name__, url_prefix="/montages")


@bp.route("/")
def index():
    """Affiche la page Montages (contenu à venir)."""
    return render_template("placeholder.html", titre="Montages")
