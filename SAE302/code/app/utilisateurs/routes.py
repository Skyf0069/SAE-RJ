"""Pages de gestion des comptes : liste, ajout, modification, suppression."""
from flask import (Blueprint, abort, flash, g, redirect, render_template,
                   request, url_for)

from app import db
from app.auth.droits import ADMINISTRATION, privilege_requis
from app.models.role import Role
from app.models.utilisateur import Utilisateur

bp = Blueprint("utilisateurs", __name__, url_prefix="/utilisateurs")

DERNIER_ADMIN = ("Il doit rester au moins un administrateur : le nombre "
                 "d'administrateurs ne peut pas être 0.")


def trouver(utilisateur_id):
    """Renvoie le compte demandé, ou une page 404."""
    return db.session.get(Utilisateur, utilisateur_id) or abort(404)


def lire_role():
    """Renvoie le rôle choisi dans le formulaire, ou None."""
    role_id = request.form.get("role_id", type=int)
    return db.session.get(Role, role_id) if role_id else None


@bp.route("/")
@privilege_requis(ADMINISTRATION)
def index():
    """Affiche la liste des comptes et le formulaire d'ajout."""
    return afficher()


def afficher(saisie=None, code=200):
    """Prépare la page de la liste (avec la saisie en cours s'il y a une erreur)."""
    roles = Role.liste()
    return render_template(
        "utilisateurs.html", utilisateurs=Utilisateur.liste(), roles=roles,
        noms_roles={r.id: r.nom for r in roles}, saisie=saisie), code


@bp.route("/ajouter", methods=["POST"])
@privilege_requis(ADMINISTRATION)
def ajouter():
    """Crée un compte : identifiant unique, nom, mot de passe haché, rôle."""
    identifiant = request.form.get("identifiant", "").strip()
    nom = request.form.get("nom", "").strip()
    mot_de_passe = request.form.get("mot_de_passe", "")
    role = lire_role()
    probleme = Utilisateur.probleme_mot_de_passe(mot_de_passe)
    if not identifiant or not nom or role is None:
        flash("L'identifiant, le nom et le rôle sont obligatoires.", "erreur")
    elif len(identifiant) > 30 or len(nom) > 60:
        flash("Identifiant (30 caractères) ou nom (60 caractères) trop long.", "erreur")
    elif Utilisateur.existe(identifiant):
        flash("Un compte utilise déjà cet identifiant.", "erreur")
    elif probleme:
        flash(probleme, "erreur")
    else:
        Utilisateur.ajoute(identifiant, nom, mot_de_passe, role.id)
        flash(f"Compte « {identifiant} » créé.", "succes")
        return redirect(url_for("utilisateurs.index"))
    return afficher(request.form, 400)


@bp.route("/<int:utilisateur_id>/modifier", methods=["GET", "POST"])
@privilege_requis(ADMINISTRATION)
def modifier(utilisateur_id):
    """Change le nom et le rôle d'un compte, et son mot de passe si on en saisit un."""
    u = trouver(utilisateur_id)
    if request.method == "GET":
        return render_template("utilisateur_modifier.html", u=u, roles=Role.liste())

    nom = request.form.get("nom", "").strip()
    nouveau_mdp = request.form.get("mot_de_passe", "")
    role = lire_role()
    perd_admin = role is not None and u.est_admin() and not role.privileges & ADMINISTRATION
    if not nom or len(nom) > 60 or role is None:
        erreur = "Le nom (60 caractères au plus) et le rôle sont obligatoires."
    elif perd_admin and u.est_dernier_admin():
        erreur = DERNIER_ADMIN
    elif perd_admin and u.id == g.utilisateur.id:
        erreur = "Vous ne pouvez pas retirer vos propres droits d'administration."
    else:
        erreur = Utilisateur.probleme_mot_de_passe(nouveau_mdp) if nouveau_mdp else None
    if erreur:
        flash(erreur, "erreur")
        return redirect(url_for("utilisateurs.modifier", utilisateur_id=u.id))

    u.nom, u.role_id = nom, role.id
    if nouveau_mdp:
        u.definir_mot_de_passe(nouveau_mdp)
    db.session.commit()
    flash(f"Compte « {u.identifiant} » modifié.", "succes")
    return redirect(url_for("utilisateurs.index"))


@bp.route("/<int:utilisateur_id>/supprimer", methods=["GET", "POST"])
@privilege_requis(ADMINISTRATION)
def supprimer(utilisateur_id):
    """Supprime un compte après confirmation, sauf le dernier admin ou soi-même."""
    u = trouver(utilisateur_id)
    if u.est_dernier_admin():
        flash(DERNIER_ADMIN, "erreur")
    elif u.id == g.utilisateur.id:
        flash("Vous ne pouvez pas supprimer votre propre compte.", "erreur")
    elif request.method == "GET":
        return render_template(
            "confirmer.html", titre="Supprimer un compte",
            question=f"Supprimer le compte « {u.identifiant} » ({u.nom}) ?",
            retour=url_for("utilisateurs.index"))
    else:
        identifiant = u.identifiant
        u.supprime()
        flash(f"Compte « {identifiant} » supprimé.", "succes")
    return redirect(url_for("utilisateurs.index"))
