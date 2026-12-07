"""Module « Connexion » (squelette : page à venir)."""
from flask import Blueprint, render_template

bp = Blueprint("auth", __name__, url_prefix="/connexion")


@bp.route("/")
def index():
    return render_template("placeholder.html", titre="Connexion")
