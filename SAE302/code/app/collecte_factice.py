"""Collecte factice : mêmes fonctions que la vraie collecte de Rayane, mais
renvoie de fausses données pour développer le web sans les machines."""
import re


class ServeurInjoignable(Exception):
    """Erreur levée quand un serveur ne répond pas."""


def ip_valide(texte: str) -> bool:
    """Vrai si le texte est une adresse IPv4 correcte (4 nombres de 0 à 255)."""
    return re.fullmatch(r"(\d{1,3}\.){3}\d{1,3}", texte or "") is not None \
        and all(0 <= int(o) <= 255 for o in texte.split("."))


def ping(ip: str) -> bool:
    """Dit si la machine répond (factice : toujours oui)."""
    return True


def montages_disponibles(ip: str) -> list[dict]:
    """Liste les points de montage d'une machine (factice : liste fixe)."""
    return [
        {"point": "/", "fs": "ext4", "device": "/dev/sda1"},
        {"point": "/home", "fs": "ext4", "device": "/dev/sdb1"},
        {"point": "/boot", "fs": "vfat", "device": "/dev/sda2"},
    ]


def statistiques(ip: str, points: list[str]) -> list[dict]:
    """Renvoie l'occupation de chaque point : total, utilisé, libre et pourcentages."""
    exemple = {
        "/": dict(total=20511272, utilises=8200000, libres=12311272),
        "/home": dict(total=10255636, utilises=1234567, libres=9021069),
        "/boot": dict(total=524288, utilises=104857, libres=419431),
    }
    res = []
    for p in points:
        d = exemple.get(p, dict(total=1000000, utilises=500000, libres=500000))
        pct_u = round(d["utilises"] / d["total"] * 100, 1)
        pct_l = round(d["libres"] / d["total"] * 100, 1)
        res.append({"point": p, **d, "pct_utilises": pct_u, "pct_libres": pct_l})
    return res
