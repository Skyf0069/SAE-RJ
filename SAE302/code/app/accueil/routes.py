"""Page d'accueil : tableau de bord avec les compteurs."""
from flask import Blueprint, render_template
from app.models import Serveur, MontageSuivi, Utilisateur

bp = Blueprint("accueil", __name__)


@bp.route("/")
def index():
    """Affiche le tableau de bord (nombre de serveurs, montages, utilisateurs)."""
    chiffres = {
        "serveurs": Serveur.query.count(),
        "montages": MontageSuivi.query.count(),
        "utilisateurs": Utilisateur.query.count(),
    }
    return render_template("accueil.html", chiffres=chiffres)
