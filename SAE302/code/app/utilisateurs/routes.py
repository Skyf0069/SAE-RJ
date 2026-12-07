"""Module « Utilisateurs » (squelette : page à venir)."""
from flask import Blueprint, render_template

bp = Blueprint("utilisateurs", __name__, url_prefix="/utilisateurs")


@bp.route("/")
def index():
    return render_template("placeholder.html", titre="Utilisateurs")
