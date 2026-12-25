"""Page de connexion (identifiant + mot de passe) et déconnexion.

Pas d'inscription publique : les comptes sont créés par un administrateur.
"""
from flask import (Blueprint, g, redirect, render_template, request, session,
                   url_for)

from app.auth import blocage
from app.models.utilisateur import Utilisateur

bp = Blueprint("auth", __name__, url_prefix="/connexion")


@bp.route("/", methods=["GET", "POST"])
def index():
    """Affiche le formulaire et ouvre la session si les identifiants sont bons."""
    if request.method == "GET":
        if g.utilisateur:
            return redirect(url_for("accueil.index"))
        return render_template("connexion.html")

    identifiant = request.form.get("identifiant", "").strip()
    cle = (request.remote_addr, identifiant.lower())
    if blocage.est_bloque(cle):
        return render_template(
            "connexion.html",
            erreur="Trop d'essais : attendez 5 minutes."), 429

    utilisateur = Utilisateur.par_identifiant(identifiant)
    if utilisateur and utilisateur.verifie_mot_de_passe(request.form.get("mot_de_passe", "")):
        blocage.oublier(cle)
        session.clear()
        session.permanent = True
        session["utilisateur_id"] = utilisateur.id
        return redirect(url_for("accueil.index"))

    blocage.noter_echec(cle)
    return render_template(
        "connexion.html", erreur="Identifiant ou mot de passe incorrect."), 401


@bp.route("/deconnexion")
def deconnexion():
    """Ferme la session et renvoie vers la page de connexion."""
    session.clear()
    return redirect(url_for("auth.index"))
