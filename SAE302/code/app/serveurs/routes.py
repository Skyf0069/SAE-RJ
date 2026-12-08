"""Pages des machines supervisées : liste, ajout, modification de l'IP, suppression."""
from flask import (Blueprint, render_template, request, redirect,
                   url_for, flash)
from app import db
from app.models.serveur import Serveur
from app.models.montage import MontageSuivi
from app.collecte_factice import ip_valide

bp = Blueprint("serveurs", __name__, url_prefix="/serveurs")


@bp.route("/")
def index():
    """Affiche la liste des machines et le formulaire d'ajout."""
    return render_template("serveurs.html", serveurs=Serveur.liste())


@bp.route("/ajouter", methods=["POST"])
def ajouter():
    """Ajoute une machine après vérification du nom et de l'adresse IP."""
    nom = request.form.get("nom", "").strip()
    ip = request.form.get("ip", "").strip()
    if not nom or not ip:
        flash("Le nom et l'adresse IP sont obligatoires.", "erreur")
    elif not ip_valide(ip):
        flash("L'adresse IP n'est pas valide.", "erreur")
    elif Serveur.existe(nom):
        flash("Une machine porte déjà ce nom.", "erreur")
    elif Serveur.ip_existe(ip):
        flash("Cette adresse IP est déjà utilisée.", "erreur")
    else:
        db.session.add(Serveur(nom=nom, ip=ip))
        db.session.commit()
        flash("Machine « %s » ajoutée." % nom, "succes")
    return redirect(url_for("serveurs.index"))


@bp.route("/<int:serveur_id>/modifier", methods=["POST"])
def modifier(serveur_id):
    """Modifie l'adresse IP d'une machine."""
    serveur = db.session.get(Serveur, serveur_id)
    if serveur is None:
        flash("Machine introuvable.", "erreur")
        return redirect(url_for("serveurs.index"))
    ip = request.form.get("ip", "").strip()
    autre = db.session.query(Serveur).filter_by(ip=ip).first()
    if not ip_valide(ip):
        flash("L'adresse IP n'est pas valide.", "erreur")
    elif autre is not None and autre.id != serveur.id:
        flash("Cette adresse IP est déjà utilisée.", "erreur")
    else:
        serveur.ip = ip
        db.session.commit()
        flash("Adresse IP de « %s » modifiée." % serveur.nom, "succes")
    return redirect(url_for("serveurs.index"))


@bp.route("/<int:serveur_id>/supprimer", methods=["POST"])
def supprimer(serveur_id):
    """Supprime une machine et ses points de montage suivis."""
    serveur = db.session.get(Serveur, serveur_id)
    if serveur is None:
        flash("Machine introuvable.", "erreur")
        return redirect(url_for("serveurs.index"))
    for m in MontageSuivi.de_serveur(serveur.id):
        db.session.delete(m)
    nom = serveur.nom
    db.session.delete(serveur)
    db.session.commit()
    flash("Machine « %s » supprimée." % nom, "succes")
    return redirect(url_for("serveurs.index"))
