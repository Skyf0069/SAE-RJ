"""Page de connexion (identifiant + mot de passe).

Pas d'inscription publique : les comptes sont créés par un administrateur
dans l'application.
"""
from flask import (Blueprint, render_template, request, redirect,
                   url_for, session)
from app.models.utilisateur import Utilisateur

bp = Blueprint("auth", __name__, url_prefix="/connexion")


@bp.route("/", methods=["GET", "POST"])
def index():
    """Affiche le formulaire et ouvre la session si les identifiants sont bons."""
    if request.method == "POST":
        identifiant = request.form.get("identifiant", "").strip()
        mot_de_passe = request.form.get("mot_de_passe", "")
        utilisateur = Utilisateur.par_identifiant(identifiant)
        if utilisateur and utilisateur.verifie_mot_de_passe(mot_de_passe):
            session["utilisateur_id"] = utilisateur.id
            session["utilisateur_nom"] = utilisateur.nom
            return redirect(url_for("accueil.index"))
        return render_template(
            "connexion.html",
            erreur="Identifiant ou mot de passe incorrect."), 401
    return render_template("connexion.html")


@bp.route("/deconnexion")
def deconnexion():
    """Ferme la session et renvoie vers la page de connexion."""
    session.clear()
    return redirect(url_for("auth.index"))
