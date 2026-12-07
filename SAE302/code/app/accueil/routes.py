"""Accueil : tableau de bord (squelette)."""
from flask import Blueprint, render_template
from app.models import Serveur, MontageSuivi, Utilisateur

bp = Blueprint("accueil", __name__)


@bp.route("/")
def index():
    chiffres = {
        "serveurs": Serveur.query.count(),
        "montages": MontageSuivi.query.count(),
        "utilisateurs": Utilisateur.query.count(),
    }
    return render_template("accueil.html", chiffres=chiffres)
