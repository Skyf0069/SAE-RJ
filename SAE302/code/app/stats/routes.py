"""Module « Statistiques disque » : affiche l'occupation récupérée sur les machines."""
from flask import Blueprint, render_template
from app.models import Serveur, MontageSuivi
# Collecte factice pour l'instant ; remplacée par app.collecte (Rayane) quand les VM sont prêtes.
from app.collecte_factice import statistiques, ServeurInjoignable

bp = Blueprint("stats", __name__, url_prefix="/stats")


@bp.route("/")
def index():
    machines = Serveur.query.all()
    lignes = []
    for m in machines:
        points = [pt.point for pt in MontageSuivi.de_serveur(m.id)]
        try:
            stats = statistiques(m.ip, points)   # peut lever ServeurInjoignable
            if not stats:
                lignes.append({"machine": m.nom, "injoignable": True})
            for st in stats:
                lignes.append({"machine": m.nom, "injoignable": False, **st})
        except ServeurInjoignable:
            lignes.append({"machine": m.nom, "injoignable": True})
    return render_template("stats.html", machines=machines, lignes=lignes)
