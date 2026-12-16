"""Pages de gestion des comptes : liste, ajout, modification, suppression."""
from flask import (Blueprint, render_template, request, redirect, url_for, flash)
from app import db
from app.models.utilisateur import Utilisateur
from app.models.role import Role

bp = Blueprint("utilisateurs", __name__, url_prefix="/utilisateurs")

DERNIER_ADMIN = "Il doit rester au moins un administrateur : le nombre d'administrateurs ne peut pas être 0."


@bp.route("/")
def index():
    """Affiche la liste des comptes et le formulaire d'ajout."""
    return render_template("utilisateurs.html",
                           utilisateurs=Utilisateur.liste(), roles=Role.liste())


@bp.route("/ajouter", methods=["POST"])
def ajouter():
    """Crée un compte : identifiant unique, nom, mot de passe haché, rôle."""
    identifiant = request.form.get("identifiant", "").strip()
    nom = request.form.get("nom", "").strip()
    mot_de_passe = request.form.get("mot_de_passe", "")
    role_id = request.form.get("role_id", type=int)
    if not identifiant or not nom or not mot_de_passe or not role_id:
        flash("Identifiant, nom, mot de passe et rôle sont obligatoires.", "erreur")
    elif Utilisateur.existe(identifiant):
        flash("Un compte utilise déjà cet identifiant.", "erreur")
    elif db.session.get(Role, role_id) is None:
        flash("Rôle inconnu.", "erreur")
    else:
        u = Utilisateur(identifiant=identifiant, nom=nom, role_id=role_id)
        u.definir_mot_de_passe(mot_de_passe)
        db.session.add(u)
        db.session.commit()
        flash("Compte « %s » créé." % identifiant, "succes")
    return redirect(url_for("utilisateurs.index"))


@bp.route("/<int:utilisateur_id>/modifier", methods=["POST"])
def modifier(utilisateur_id):
    """Change le nom et le rôle d'un compte, et son mot de passe si fourni."""
    u = db.session.get(Utilisateur, utilisateur_id)
    if u is None:
        flash("Compte introuvable.", "erreur")
        return redirect(url_for("utilisateurs.index"))
    role_id = request.form.get("role_id", type=int)
    nouveau_role = db.session.get(Role, role_id) if role_id else None
    nouveau_est_admin = bool(nouveau_role and (nouveau_role.privileges & 4))
    # Garde-fou : ne pas retirer le rôle d'administration au dernier admin.
    if (u.est_admin() and nouveau_role is not None
            and not nouveau_est_admin and Utilisateur.nb_admins() <= 1):
        flash(DERNIER_ADMIN, "erreur")
        return redirect(url_for("utilisateurs.index"))
    nom = request.form.get("nom", "").strip()
    nouveau_mdp = request.form.get("mot_de_passe", "")
    if nouveau_role is not None:
        u.role_id = nouveau_role.id
    if nom:
        u.nom = nom
    if nouveau_mdp:
        u.definir_mot_de_passe(nouveau_mdp)
    db.session.commit()
    flash("Compte « %s » modifié." % u.identifiant, "succes")
    return redirect(url_for("utilisateurs.index"))


@bp.route("/<int:utilisateur_id>/supprimer", methods=["POST"])
def supprimer(utilisateur_id):
    """Supprime un compte, sauf s'il s'agit du dernier administrateur."""
    u = db.session.get(Utilisateur, utilisateur_id)
    if u is None:
        flash("Compte introuvable.", "erreur")
    elif u.est_admin() and Utilisateur.nb_admins() <= 1:
        flash(DERNIER_ADMIN, "erreur")
    else:
        identifiant = u.identifiant
        db.session.delete(u)
        db.session.commit()
        flash("Compte « %s » supprimé." % identifiant, "succes")
    return redirect(url_for("utilisateurs.index"))
