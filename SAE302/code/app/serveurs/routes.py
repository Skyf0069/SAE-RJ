"""Pages des machines supervisées : liste, ajout, modification de l'IP, suppression."""
from flask import (Blueprint, abort, flash, redirect, render_template, request,
                   url_for)

from app import db
from app.auth.droits import GESTION, privilege_requis
from app.choix_collecte import collecte
from app.models.serveur import Serveur

bp = Blueprint("serveurs", __name__, url_prefix="/serveurs")


def lire_ip():
    """Lit l'IP du formulaire. Renvoie None si elle est mal formée.

    Les zéros en trop sont retirés (205.110.05.117 devient 205.110.5.117) :
    sinon le système peut lire « 010 » en octal et viser une autre machine.
    """
    texte = request.form.get("ip", "").strip()
    if not collecte().ip_valide(texte):
        return None
    return ".".join(str(int(nombre)) for nombre in texte.split("."))


def trouver(serveur_id):
    """Renvoie la machine demandée, ou une page 404."""
    return db.session.get(Serveur, serveur_id) or abort(404)


@bp.route("/")
@privilege_requis(GESTION)
def index():
    """Affiche la liste des machines et le formulaire d'ajout."""
    return render_template("serveurs.html", serveurs=Serveur.liste())


@bp.route("/ajouter", methods=["POST"])
@privilege_requis(GESTION)
def ajouter():
    """Ajoute une machine après vérification du nom et de l'adresse IP."""
    nom = request.form.get("nom", "").strip()
    ip = lire_ip()
    if not nom or len(nom) > 50:
        flash("Le nom d'hôte est obligatoire (50 caractères au plus).", "erreur")
    elif ip is None:
        flash("L'adresse IP est mal formée (exemple : 192.168.122.100).", "erreur")
    elif Serveur.existe(nom):
        flash("Un serveur avec ce nom d'hôte existe déjà.", "erreur")
    elif Serveur.par_ip(ip):
        flash("Un serveur avec cette adresse IP existe déjà.", "erreur")
    else:
        Serveur.ajoute(nom, ip)
        flash(f"Machine « {nom} » ajoutée.", "succes")
        verifier_reponse(ip)
        return redirect(url_for("serveurs.index"))
    # En cas d'erreur, on réaffiche la même vue sans perdre la saisie.
    return render_template("serveurs.html", serveurs=Serveur.liste(),
                           saisie=request.form), 400


def verifier_reponse(ip):
    """Prévient, sans bloquer, si la machine ne répond pas encore."""
    outil = collecte()
    if not outil.ping(ip):
        flash("Attention : cette machine ne répond pas au ping.", "alerte")
        return
    try:
        outil.montages_disponibles(ip)
    except outil.ServeurInjoignable:
        flash("Attention : la machine répond au ping, mais pas à la collecte SSH "
              "(voir le guide d'installation).", "alerte")


@bp.route("/<int:serveur_id>/modifier", methods=["GET", "POST"])
@privilege_requis(GESTION)
def modifier(serveur_id):
    """Vue de modification : seule l'adresse IP change."""
    serveur = trouver(serveur_id)
    if request.method == "GET":
        return render_template("serveur_modifier.html", serveur=serveur)
    ip = lire_ip()
    autre = Serveur.par_ip(ip) if ip else None
    if ip is None:
        flash("L'adresse IP est mal formée : la machine n'a pas été modifiée.", "erreur")
    elif autre is not None and autre.id != serveur.id:
        flash("Un serveur avec cette adresse IP existe déjà.", "erreur")
    else:
        serveur.change_ip(ip)
        flash(f"Adresse IP de « {serveur.nom} » modifiée.", "succes")
    return redirect(url_for("serveurs.index"))


@bp.route("/<int:serveur_id>/supprimer", methods=["GET", "POST"])
@privilege_requis(GESTION)
def supprimer(serveur_id):
    """Demande confirmation, puis supprime la machine et ses points suivis."""
    serveur = trouver(serveur_id)
    if request.method == "GET":
        return render_template(
            "confirmer.html", titre="Supprimer une machine",
            question=f"Supprimer la machine « {serveur.nom} » ({serveur.ip}) "
                     "et ses points de montage suivis ?",
            retour=url_for("serveurs.index"))
    nom = serveur.nom
    serveur.supprime()
    flash(f"Machine « {nom} » supprimée.", "succes")
    return redirect(url_for("serveurs.index"))
