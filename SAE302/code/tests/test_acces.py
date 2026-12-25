"""Connexion, droits par page, menu grisé, formulaires protégés."""
import pytest
from conftest import MDP, texte

PAGES = {"/stats/": 1, "/serveurs/": 2, "/montages/": 2, "/montages/1": 2,
         "/serveurs/1/modifier": 2, "/serveurs/1/supprimer": 2,
         "/utilisateurs/": 4, "/utilisateurs/1/modifier": 4, "/utilisateurs/1/supprimer": 4}
ENVOIS = {"/serveurs/ajouter": 2, "/serveurs/1/modifier": 2, "/serveurs/1/supprimer": 2,
          "/montages/1/ajouter": 2, "/montages/1/supprimer": 2,
          "/utilisateurs/ajouter": 4, "/utilisateurs/1/modifier": 4, "/utilisateurs/1/supprimer": 4}
ROLES = {"util": 1, "gest": 3, "admin": 7}


@pytest.mark.parametrize("url", ["/", *PAGES])
def test_sans_session_on_va_a_la_connexion(anonyme, url):
    r = anonyme.get(url)
    assert r.status_code == 302 and r.location.endswith("/connexion/")


@pytest.mark.parametrize("compte", ROLES)
@pytest.mark.parametrize("url", PAGES)
def test_droits_en_lecture(request, compte, url):
    r = request.getfixturevalue(compte).get(url)
    if ROLES[compte] & PAGES[url]:
        assert r.status_code in (200, 302)
    else:
        assert r.status_code == 403


@pytest.mark.parametrize("compte", ["util", "gest"])
@pytest.mark.parametrize("url", ENVOIS)
def test_droits_en_ecriture(request, compte, url):
    if not ROLES[compte] & ENVOIS[url]:
        assert request.getfixturevalue(compte).post(url).status_code == 403


def test_menu_grise_selon_le_role(util, gest, admin):
    assert util.get("/").get_data(as_text=True).count('class="nav-inactif"') == 3
    assert gest.get("/").get_data(as_text=True).count('class="nav-inactif"') == 1
    assert admin.get("/").get_data(as_text=True).count('class="nav-inactif"') == 0


def test_deconnexion_seulement_avec_une_session(anonyme, util):
    assert "Déconnexion" not in texte(anonyme.get("/connexion/"))
    assert "Déconnexion" in texte(util.get("/"))
    util.get("/connexion/deconnexion")
    assert util.get("/").status_code == 302


def test_mauvais_mot_de_passe(anonyme):
    r = anonyme.connecter("admin", "faux-mot-de-passe")
    assert r.status_code == 401 and "incorrect" in texte(r)


def test_blocage_apres_cinq_echecs(anonyme):
    for _ in range(5):
        assert anonyme.connecter("admin", "faux").status_code == 401
    assert anonyme.connecter("admin", MDP).status_code == 429
    assert anonyme.connecter("util", MDP).status_code == 200


def test_formulaire_sans_jeton_refuse(admin):
    r = admin.post("/serveurs/ajouter", jeton="faux", nom="x", ip="10.0.0.9")
    assert r.status_code == 400


def test_compte_supprime_perd_l_acces_tout_de_suite(admin, util):
    admin.post("/utilisateurs/1/supprimer")
    assert util.get("/stats/").status_code == 302
