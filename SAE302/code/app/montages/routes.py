"""Pages des points de montage : choix d'une machine, puis ses deux listes.

Comme demandé par le sujet, les erreurs sont silencieuses : sans sélection, ou si
le point est déjà suivi, il ne se passe rien.
"""
from flask import Blueprint, abort, redirect, render_template, request, url_for

from app import db
from app.auth.droits import GESTION, privilege_requis
from app.choix_collecte import collecte
from app.models.montage import MontageSuivi
from app.models.serveur import Serveur

bp = Blueprint("montages", __name__, url_prefix="/montages")


def trouver(serveur_id):
    """Renvoie la machine demandée, ou une page 404."""
    return db.session.get(Serveur, serveur_id) or abort(404)


@bp.route("/")
@privilege_requis(GESTION)
def index():
    """Affiche la liste des machines pour en choisir une."""
    serveur_id = request.args.get("serveur", type=int)
    if serveur_id is not None:
        return redirect(url_for("montages.machine", serveur_id=serveur_id))
    return render_template("montages_choix.html", serveurs=Serveur.liste())


@bp.route("/<int:serveur_id>")
@privilege_requis(GESTION)
def machine(serveur_id):
    """Affiche les points suivis et les points disponibles de la machine."""
    serveur = trouver(serveur_id)
    outil = collecte()
    injoignable = False
    try:
        disponibles = outil.montages_disponibles(serveur.ip)
    except outil.ServeurInjoignable:
        disponibles, injoignable = [], True
    return render_template(
        "montages.html", serveur=serveur, injoignable=injoignable,
        suivis=MontageSuivi.de_serveur(serveur.id), disponibles=disponibles,
        types={d["point"]: d["fs"] for d in disponibles})


@bp.route("/<int:serveur_id>/ajouter", methods=["POST"])
@privilege_requis(GESTION)
def ajouter(serveur_id):
    """Suit le point sélectionné, s'il existe vraiment sur la machine."""
    serveur = trouver(serveur_id)
    point = request.form.get("point", "")
    if point:
        outil = collecte()
        try:
            existants = [d["point"] for d in outil.montages_disponibles(serveur.ip)]
        except outil.ServeurInjoignable:
            existants = []
        if point in existants:
            MontageSuivi.ajoute(serveur.id, point)
    return redirect(url_for("montages.machine", serveur_id=serveur.id))


@bp.route("/<int:serveur_id>/supprimer", methods=["POST"])
@privilege_requis(GESTION)
def supprimer(serveur_id):
    """Arrête de suivre le point sélectionné."""
    serveur = trouver(serveur_id)
    montage_id = request.form.get("montage", type=int)
    if montage_id is not None:
        MontageSuivi.retire(serveur.id, montage_id)
    return redirect(url_for("montages.machine", serveur_id=serveur.id))
