"""Module « Points de montage » (squelette : page à venir)."""
from flask import Blueprint, render_template

bp = Blueprint("montages", __name__, url_prefix="/montages")


@bp.route("/")
def index():
    return render_template("placeholder.html", titre="Points de montage")
