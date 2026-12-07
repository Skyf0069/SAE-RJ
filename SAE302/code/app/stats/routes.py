"""Module « Statistiques disque » : affiche l'occupation récupérée sur les serveurs."""
from flask import Blueprint, render_template
from app.models import Serveur, MontageSuivi
# Collecte factice pour l'instant ; remplacée par app.collecte (Rayane) quand les VM sont prêtes.
from app.collecte_factice import statistiques, ServeurInjoignable

bp = Blueprint("stats", __name__, url_prefix="/stats")


@bp.route("/")
def index():
    serveurs = Serveur.query.all()
    lignes = []
    erreur = None
    try:
        if not serveurs:
            raise ServeurInjoignable("aucun serveur enregistré")
        for s in serveurs:
            points = [m.point for m in MontageSuivi.de_serveur(s.id)]
            for st in statistiques(s.ip, points):
                lignes.append({"serveur": s.nom, **st})
        if not lignes:
            erreur = "Erreur de récupération des données : aucune donnée reçue des serveurs."
    except Exception:
        erreur = "Erreur de récupération des données : aucun serveur n'a répondu."
    return render_template("stats.html", lignes=lignes, erreur=erreur)
