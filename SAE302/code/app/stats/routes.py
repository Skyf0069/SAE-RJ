"""Page des statistiques disque des machines supervisées."""
from flask import Blueprint, render_template
from app.models import Serveur, MontageSuivi
from app.collecte_factice import statistiques, ServeurInjoignable

bp = Blueprint("stats", __name__, url_prefix="/stats")


@bp.route("/")
def index():
    """Affiche l'occupation disque, une ligne par point de montage."""
    machines = Serveur.query.all()
    lignes = []
    for m in machines:
        points = [pt.point for pt in MontageSuivi.de_serveur(m.id)]
        try:
            stats = statistiques(m.ip, points)
            if not stats:
                lignes.append({"machine": m.nom, "injoignable": True})
            for st in stats:
                lignes.append({"machine": m.nom, "injoignable": False, **st})
        except ServeurInjoignable:
            lignes.append({"machine": m.nom, "injoignable": True})
    return render_template("stats.html", machines=machines, lignes=lignes)
