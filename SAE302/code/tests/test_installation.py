"""Données de départ et commande de création de l'administrateur."""
from app.installation import initialiser_base
from app.models import Privilege, Role, Utilisateur


def test_privileges_et_roles_du_sujet(app):
    with app.app_context():
        initialiser_base()  # une 2e fois : rien en double
        assert [p.id for p in Privilege.liste()] == [1, 2, 4]
        assert [(r.id, r.nom, r.privileges) for r in Role.liste()] == [
            (1, "utilisateur", 1), (2, "gestionnaire", 3), (3, "administrateur", 7)]


def test_creer_admin(app, monkeypatch):
    lancer = app.test_cli_runner().invoke
    args = ["creer-admin", "--identifiant", "chef", "--nom", "Le chef"]
    assert "au moins 8" in lancer(args=args, input="court\ncourt\n").output
    assert "créé" in lancer(args=args, input="motdepasse1\nmotdepasse1\n").output
    assert "déjà" in lancer(args=args, input="motdepasse1\nmotdepasse1\n").output
    with app.app_context():
        assert Utilisateur.par_identifiant("chef").est_admin()
