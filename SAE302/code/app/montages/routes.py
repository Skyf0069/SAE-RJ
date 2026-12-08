"""Pages des points de montage : choix d'une machine, suivi et retrait des points."""
from flask import (Blueprint, render_template, request, redirect, url_for)
from app import db
from app.models.serveur import Serveur
from app.models.montage import MontageSuivi
from app.collecte_factice import montages_disponibles, ServeurInjoignable

bp = Blueprint("montages", __name__, url_prefix="/montages")


@bp.route("/")
def index():
    """Affiche, pour la machine choisie, ses points suivis et ses points disponibles."""
    serveurs = Serveur.liste()
    serveur_id = request.args.get("serveur", type=int)
    serveur = db.session.get(Serveur, serveur_id) if serveur_id else None
    suivis, disponibles = [], []
    if serveur:
        suivis = MontageSuivi.de_serveur(serveur.id)
        deja = {m.point for m in suivis}
        try:
            dispo = montages_disponibles(serveur.ip)
        except ServeurInjoignable:
            dispo = []
        disponibles = [d for d in dispo if d["point"] not in deja]
    return render_template("montages.html", serveurs=serveurs, serveur=serveur,
                           suivis=suivis, disponibles=disponibles)


@bp.route("/<int:serveur_id>/ajouter", methods=["POST"])
def ajouter(serveur_id):
    """Ajoute un point au suivi de la machine (sans message, comme demandé)."""
    serveur = db.session.get(Serveur, serveur_id)
    point = request.form.get("point", "").strip()
    if serveur and point:
        deja = db.session.query(MontageSuivi).filter_by(
            serveur_id=serveur.id, point=point).first()
        if not deja:
            db.session.add(MontageSuivi(serveur_id=serveur.id, point=point))
            db.session.commit()
    return redirect(url_for("montages.index", serveur=serveur_id))


@bp.route("/<int:montage_id>/supprimer", methods=["POST"])
def supprimer(montage_id):
    """Retire un point du suivi (sans message)."""
    m = db.session.get(MontageSuivi, montage_id)
    serveur_id = m.serveur_id if m else request.args.get("serveur", type=int)
    if m:
        db.session.delete(m)
        db.session.commit()
    return redirect(url_for("montages.index", serveur=serveur_id))
