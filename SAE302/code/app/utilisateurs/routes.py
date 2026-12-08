"""Pages de gestion des comptes : liste, ajout, modification, suppression."""
from flask import (Blueprint, render_template, request, redirect, url_for, flash)
from app import db
from app.models.utilisateur import Utilisateur
from app.models.role import Role

bp = Blueprint("utilisateurs", __name__, url_prefix="/utilisateurs")


@bp.route("/")
def index():
    """Affiche la liste des comptes et le formulaire d'ajout."""
    return render_template("utilisateurs.html",
                           utilisateurs=Utilisateur.liste(), roles=Role.liste())


@bp.route("/ajouter", methods=["POST"])
def ajouter():
    """Crée un compte : nom unique, mot de passe haché, rôle."""
    nom = request.form.get("nom", "").strip()
    mot_de_passe = request.form.get("mot_de_passe", "")
    role_id = request.form.get("role_id", type=int)
    if not nom or not mot_de_passe or not role_id:
        flash("Nom, mot de passe et rôle sont obligatoires.", "erreur")
    elif Utilisateur.existe(nom):
        flash("Un compte porte déjà ce nom.", "erreur")
    elif db.session.get(Role, role_id) is None:
        flash("Rôle inconnu.", "erreur")
    else:
        u = Utilisateur(nom=nom, role_id=role_id)
        u.definir_mot_de_passe(mot_de_passe)
        db.session.add(u)
        db.session.commit()
        flash("Compte « %s » créé." % nom, "succes")
    return redirect(url_for("utilisateurs.index"))


@bp.route("/<int:utilisateur_id>/modifier", methods=["POST"])
def modifier(utilisateur_id):
    """Change le rôle d'un compte et, si un mot de passe est fourni, le remplace."""
    u = db.session.get(Utilisateur, utilisateur_id)
    if u is None:
        flash("Compte introuvable.", "erreur")
        return redirect(url_for("utilisateurs.index"))
    role_id = request.form.get("role_id", type=int)
    nouveau_mdp = request.form.get("mot_de_passe", "")
    if role_id and db.session.get(Role, role_id):
        u.role_id = role_id
    if nouveau_mdp:
        u.definir_mot_de_passe(nouveau_mdp)
    db.session.commit()
    flash("Compte « %s » modifié." % u.nom, "succes")
    return redirect(url_for("utilisateurs.index"))


@bp.route("/<int:utilisateur_id>/supprimer", methods=["POST"])
def supprimer(utilisateur_id):
    """Supprime un compte, sauf s'il s'agit du dernier administrateur."""
    u = db.session.get(Utilisateur, utilisateur_id)
    if u is None:
        flash("Compte introuvable.", "erreur")
    elif u.est_admin() and Utilisateur.nb_admins() <= 1:
        flash("Impossible de supprimer le dernier administrateur.", "erreur")
    else:
        nom = u.nom
        db.session.delete(u)
        db.session.commit()
        flash("Compte « %s » supprimé." % nom, "succes")
    return redirect(url_for("utilisateurs.index"))
