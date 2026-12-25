"""Machines, points de montage et comptes."""
import pytest
from conftest import MDP, texte

from app.models import MontageSuivi, Serveur, Utilisateur


def test_ajouter_une_machine(gest, app):
    assert "ajoutée" in texte(gest.post("/serveurs/ajouter", nom="srv2", ip="10.0.0.2"))
    with app.app_context():
        assert Serveur.existe("srv2")


def test_nom_en_double(gest):
    r = gest.post("/serveurs/ajouter", nom="srv1", ip="10.0.0.2")
    assert "Un serveur avec ce nom d'hôte existe déjà" in texte(r)


@pytest.mark.parametrize("ip", ["", "10.0.0", "10.0.0.256", "a.b.c.d", "10.0.0.1.2", "10.0.0.1;ls"])
def test_ip_mal_formee(gest, app, ip):
    assert "mal formée" in texte(gest.post("/serveurs/ajouter", nom="srv2", ip=ip))
    assert "mal formée" in texte(gest.post("/serveurs/1/modifier", ip=ip))
    with app.app_context():
        assert [s.ip for s in Serveur.liste()] == ["10.0.0.1"]


def test_zeros_en_trop_retires(gest, app):
    gest.post("/serveurs/ajouter", nom="srv2", ip="205.110.05.117")
    with app.app_context():
        assert Serveur.par_ip("205.110.5.117")
    assert "existe déjà" in texte(gest.post("/serveurs/ajouter", nom="srv3", ip="205.110.5.117"))


def test_modifier_ip_seulement(gest, app):
    gest.post("/serveurs/1/modifier", ip="10.0.0.7", nom="autre")
    with app.app_context():
        s = Serveur.liste()[0]
        assert (s.nom, s.ip) == ("srv1", "10.0.0.7")


def test_supprimer_machine_et_ses_montages(gest, app):
    gest.post("/montages/1/ajouter", point="/home")
    assert "Supprimer la machine" in texte(gest.get("/serveurs/1/supprimer"))
    with app.app_context():
        assert len(Serveur.liste()) == 1
    gest.post("/serveurs/1/supprimer")
    with app.app_context():
        assert not Serveur.liste() and MontageSuivi.query.count() == 0


def test_montages_silencieux(gest, app):
    for donnees in ({}, {"point": "/home"}, {"point": "/home"}, {"point": "/inconnu"}):
        r = gest.post("/montages/1/ajouter", **donnees)
        assert r.status_code == 200 and "dp-flash" not in r.get_data(as_text=True)
    assert gest.post("/montages/1/supprimer").status_code == 200
    with app.app_context():
        assert [m.point for m in MontageSuivi.de_serveur(1)] == ["/home"]
        numero = MontageSuivi.de_serveur(1)[0].id
    gest.post("/montages/1/supprimer", montage=numero)
    with app.app_context():
        assert not MontageSuivi.de_serveur(1)


def test_creer_un_compte(admin, app):
    admin.post("/utilisateurs/ajouter", identifiant="neo", nom="Neo", mot_de_passe=MDP, role_id=1)
    with app.app_context():
        u = Utilisateur.par_identifiant("neo")
        assert u.mot_de_passe != MDP and u.verifie_mot_de_passe(MDP)


def test_refus_de_creation(admin):
    base = {"identifiant": "neo", "nom": "Neo", "mot_de_passe": MDP, "role_id": 1}
    assert "au moins 8" in texte(admin.post("/utilisateurs/ajouter", **{**base, "mot_de_passe": "court"}))
    assert "déjà cet identifiant" in texte(admin.post("/utilisateurs/ajouter", **{**base, "identifiant": "util"}))
    assert "obligatoires" in texte(admin.post("/utilisateurs/ajouter", **{**base, "role_id": 9}))


def test_dernier_admin_protege(admin, app):
    assert "au moins un administrateur" in texte(admin.post("/utilisateurs/3/supprimer"))
    assert "au moins un administrateur" in texte(admin.post("/utilisateurs/3/modifier", nom="A", role_id=1))
    with app.app_context():
        assert Utilisateur.nb_admins() == 1


def test_pas_soi_meme(admin, app):
    admin.post("/utilisateurs/ajouter", identifiant="adm2", nom="B", mot_de_passe=MDP, role_id=3)
    assert "propre compte" in texte(admin.post("/utilisateurs/3/supprimer"))
    assert "vos propres droits" in texte(admin.post("/utilisateurs/3/modifier", nom="A", role_id=2))
    assert "supprimé" in texte(admin.post("/utilisateurs/4/supprimer"))


def test_modifier_sans_changer_le_mot_de_passe(admin, app):
    admin.post("/utilisateurs/1/modifier", nom="Nouveau", role_id=2)
    with app.app_context():
        u = Utilisateur.par_identifiant("util")
        assert (u.nom, u.role_id) == ("Nouveau", 2) and u.verifie_mot_de_passe(MDP)
