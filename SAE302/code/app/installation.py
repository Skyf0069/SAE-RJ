"""Mise en place de la base : tables, privilèges, rôles et premier administrateur.

Commandes (à lancer dans le dossier code/) :
    flask --app run creer-admin      crée un compte administrateur
    flask --app run etat             résume la base et la configuration
"""
import os

import click

from app import db
from app.models import Privilege, Role, Serveur, MontageSuivi, Utilisateur

# Valeurs données par le sujet (section 3).
PRIVILEGES = {
    1: "consultation des statistiques",
    2: "gestion des serveurs et des points de montage",
    4: "administration des utilisateurs",
}
ROLES = {1: ("utilisateur", 1), 2: ("gestionnaire", 3), 3: ("administrateur", 7)}


def initialiser_base():
    """Crée ce qui manque : tables, 3 privilèges et 3 rôles. Ne supprime rien."""
    db.create_all()
    for numero, nom in PRIVILEGES.items():
        if db.session.get(Privilege, numero) is None:
            db.session.add(Privilege(id=numero, nom=nom))
    for numero, (nom, privileges) in ROLES.items():
        if db.session.get(Role, numero) is None:
            db.session.add(Role(id=numero, nom=nom, privileges=privileges))
    db.session.commit()


def brancher(app):
    """Ajoute les commandes à « flask --app run »."""

    @app.cli.command("creer-admin")
    @click.option("--identifiant", prompt="Identifiant de l'administrateur")
    @click.option("--nom", prompt="Nom affiché")
    def creer_admin(identifiant, nom):
        """Crée un administrateur (le mot de passe est demandé, sans l'afficher)."""
        identifiant, nom = identifiant.strip(), nom.strip()
        if not identifiant or not nom:
            raise click.ClickException("L'identifiant et le nom sont obligatoires.")
        if Utilisateur.existe(identifiant):
            raise click.ClickException("Un compte utilise déjà cet identifiant.")
        mot_de_passe = os.environ.get("STATS_ADMIN_MDP") or click.prompt(
            "Mot de passe", hide_input=True, confirmation_prompt="Encore une fois")
        probleme = Utilisateur.probleme_mot_de_passe(mot_de_passe)
        if probleme:
            raise click.ClickException(probleme)
        Utilisateur.ajoute(identifiant, nom, mot_de_passe, role_id=3)
        click.echo(f"Administrateur « {identifiant} » créé.")

    @app.cli.command("etat")
    def etat():
        """Affiche le contenu de la base et la collecte utilisée."""
        click.echo(f"Base          : {db.engine.url.render_as_string(hide_password=True)}")
        click.echo(f"Collecte      : {app.config['COLLECTE']}")
        click.echo(f"Machines      : {Serveur.query.count()}")
        click.echo(f"Points suivis : {MontageSuivi.query.count()}")
        click.echo(f"Comptes       : {Utilisateur.query.count()} "
                   f"dont {Utilisateur.nb_admins()} administrateur(s)")
