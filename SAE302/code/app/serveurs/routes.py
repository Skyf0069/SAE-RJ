"""Module « Serveurs » (squelette : page à venir)."""
from flask import Blueprint, render_template

bp = Blueprint("serveurs", __name__, url_prefix="/serveurs")


@bp.route("/")
def index():
    return render_template("placeholder.html", titre="Machines")
