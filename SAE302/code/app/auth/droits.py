"""Contrôle des accès : session, privilèges et jeton des formulaires.

Un rôle porte une somme de privilèges (1, 2, 4). On teste un privilège avec
un ET bit à bit : 3 & 2 = 2 (vrai), 1 & 2 = 0 (faux).
"""
import hmac
import secrets
from functools import wraps

from flask import abort, g, redirect, request, session, url_for

from app import db
from app.models import Role, Utilisateur

CONSULTATION = 1
GESTION = 2
ADMINISTRATION = 4

PAGES_OUVERTES = ("auth.index", "static")


def a_droit(privilege):
    """Vrai si l'utilisateur connecté possède ce privilège."""
    return g.get("utilisateur") is not None and bool(g.privileges & privilege)


def privilege_requis(privilege):
    """Décorateur à poser sur une route : renvoie 403 sans le privilège demandé."""
    def decorateur(vue):
        @wraps(vue)
        def controle(*args, **kwargs):
            if not a_droit(privilege):
                abort(403)
            return vue(*args, **kwargs)
        return controle
    return decorateur


def jeton_formulaire():
    """Jeton secret de la session, à mettre dans chaque formulaire (anti-CSRF)."""
    if "jeton" not in session:
        session["jeton"] = secrets.token_hex(16)
    return session["jeton"]


def brancher(app):
    """Installe les contrôles faits avant chaque page."""

    @app.before_request
    def charger_utilisateur():
        """Relit le compte en base à chaque page : un droit retiré l'est tout de suite."""
        g.utilisateur, g.privileges = None, 0
        numero = session.get("utilisateur_id")
        if numero is not None and request.endpoint != "static":
            g.utilisateur = db.session.get(Utilisateur, numero)
            if g.utilisateur is None:
                session.clear()
            else:
                g.privileges = db.session.get(Role, g.utilisateur.role_id).privileges

    @app.before_request
    def exiger_connexion():
        """Sans session, toute page renvoie vers la page de connexion."""
        if g.utilisateur is None and request.endpoint not in PAGES_OUVERTES:
            return redirect(url_for("auth.index"))
        return None

    @app.before_request
    def verifier_jeton():
        """Refuse un formulaire qui ne vient pas de nos pages."""
        if request.method == "POST":
            recu = request.form.get("jeton", "")
            if not hmac.compare_digest(recu.encode(), session.get("jeton", "").encode()) or not recu:
                abort(400)

    @app.context_processor
    def pour_les_gabarits():
        """Rend ces fonctions utilisables dans les pages HTML."""
        return {
            "a_droit": a_droit, "jeton_formulaire": jeton_formulaire,
            "CONSULTATION": CONSULTATION, "GESTION": GESTION,
            "ADMINISTRATION": ADMINISTRATION,
        }
