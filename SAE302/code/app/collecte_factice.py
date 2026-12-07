"""Collecte FACTICE : mêmes fonctions que app/collecte.py (côté Rayane),
mais renvoie de fausses données, pour développer le web sans les vraies VM.
À remplacer par la vraie collecte de Rayane (tâche J10)."""
import re


class ServeurInjoignable(Exception):
    """Levée quand un serveur ne répond pas en SSH."""


def ip_valide(texte: str) -> bool:
    return re.fullmatch(r"(\d{1,3}\.){3}\d{1,3}", texte or "") is not None \
        and all(0 <= int(o) <= 255 for o in texte.split("."))


def ping(ip: str) -> bool:
    return True  # factice : on dit toujours « répond »


def montages_disponibles(ip: str) -> list[dict]:
    return [
        {"point": "/", "fs": "ext4", "device": "/dev/sda1"},
        {"point": "/home", "fs": "ext4", "device": "/dev/sdb1"},
        {"point": "/boot", "fs": "vfat", "device": "/dev/sda2"},
    ]


def statistiques(ip: str, points: list[str]) -> list[dict]:
    exemple = {
        "/": dict(total=20511272, utilises=8200000, libres=12311272),
        "/home": dict(total=10255636, utilises=1234567, libres=9021069),
        "/boot": dict(total=524288, utilises=104857, libres=419431),
    }
    res = []
    for p in points:
        d = exemple.get(p, dict(total=1000000, utilises=500000, libres=500000))
        # % calculés par rapport au total (comme la vraie collecte de Rayane) :
        # la somme peut faire < 100 % à cause des blocs réservés à root (ext4).
        pct_u = round(d["utilises"] / d["total"] * 100, 1)
        pct_l = round(d["libres"] / d["total"] * 100, 1)
        res.append({"point": p, **d, "pct_utilises": pct_u, "pct_libres": pct_l})
    return res
