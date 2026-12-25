"""Page des statistiques et lecture des vraies sorties de fstab et df."""
import pytest
from conftest import texte

from app import collecte_factice, collecte_ssh

FSTAB = """# /etc/fstab
UUID=1234 /        ext4 errors=remount-ro 0 1
UUID=5678 none     swap sw 0 0
/srv/d1.img /data1 ext4 loop,nofail 0 0
/srv/d2.img /data2 vfat loop,nofail 0 0
/dev/sdc1 /mes\\040docs ext3 defaults 0 2
tmpfs /tmp tmpfs defaults 0 0
"""
DF = """Filesystem     1024-blocks    Used Available Capacity Mounted on
/dev/loop0          186299   51264    120699      30% /data1
/dev/sda1         20511272 8200000  11246000      43% /
"""


def test_lire_fstab():
    assert collecte_ssh.lire_fstab(FSTAB) == [
        {"point": "/", "fs": "ext4", "device": "UUID=1234"},
        {"point": "/data1", "fs": "ext4", "device": "/srv/d1.img"},
        {"point": "/data2", "fs": "vfat", "device": "/srv/d2.img"}]


def test_lire_df_ignore_un_point_non_monte():
    # /data2 n'est pas monté : df donne alors la partition qui le contient (/).
    assert collecte_ssh.lire_df(DF, ["/data1", "/data2"]) == [
        {"point": "/data1", "total": 186299, "utilises": 51264, "libres": 120699,
         "pct_utilises": 27.5, "pct_libres": 64.8}]


@pytest.mark.parametrize("module", [collecte_ssh, collecte_factice])
def test_meme_contrat(module):
    for nom in ("ip_valide", "ping", "montages_disponibles", "statistiques"):
        assert callable(getattr(module, nom))
    assert issubclass(module.ServeurInjoignable, Exception)
    assert module.ip_valide("192.168.122.100") and not module.ip_valide("192.168.122.300")


def test_aucune_commande_lancee_avec_une_ip_douteuse(monkeypatch):
    monkeypatch.setattr(collecte_ssh.subprocess, "run", lambda *a, **k: pytest.fail("commande lancée"))
    with pytest.raises(collecte_ssh.ServeurInjoignable):
        collecte_ssh.statistiques("-oProxyCommand=ls", ["/"])


def test_choix_puis_tableau(gest):
    gest.post("/montages/1/ajouter", point="/home")
    assert "srv1" in texte(gest.get("/stats/"))
    page = texte(gest.get("/stats/resultat?serveur=1"))
    assert "/home" in page and "10\u202f255\u202f636" in page and "12.0 %" in page


def test_aucune_machine_choisie(util):
    r = util.get("/stats/resultat")
    assert r.status_code == 400 and "au moins une machine" in texte(r)


def test_une_machine_injoignable_ne_bloque_pas_les_autres(gest, monkeypatch):
    gest.post("/serveurs/ajouter", nom="srv2", ip="10.0.0.2")
    gest.post("/montages/1/ajouter", point="/")
    gest.post("/montages/2/ajouter", point="/")
    vraie = collecte_factice.statistiques

    def panne(ip, points):
        if ip == "10.0.0.1":
            raise collecte_factice.ServeurInjoignable
        return vraie(ip, points)

    monkeypatch.setattr(collecte_factice, "statistiques", panne)
    page = texte(gest.get("/stats/resultat?serveur=1&serveur=2"))
    assert "Injoignable" in page and "20\u202f511\u202f272" in page
