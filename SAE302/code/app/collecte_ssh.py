"""Vraie collecte : lit /etc/fstab et « df -k » sur les machines, par SSH.

Même contrat que collecte_factice.py. Sur chaque machine, le compte dédié
« diskstat » n'accepte que ces deux commandes (voir filtre.sh, comme au TP5 de R202).
"""
import re
import subprocess

from config import Config

TYPES_SUIVIS = ("ext2", "ext3", "ext4", "vfat")
# Caractères acceptés par filtre.sh dans un point de montage.
POINT_ACCEPTE = re.compile(r"/[A-Za-z0-9._/-]*")


class ServeurInjoignable(Exception):
    """Erreur levée quand un serveur ne répond pas."""


def ip_valide(texte: str) -> bool:
    """Vrai si le texte est une adresse IPv4 correcte (4 nombres de 0 à 255)."""
    return re.fullmatch(r"([0-9]{1,3}\.){3}[0-9]{1,3}", texte or "") is not None \
        and all(int(nombre) <= 255 for nombre in texte.split("."))


def ping(ip: str) -> bool:
    """Envoie un seul ping et dit si la machine a répondu."""
    if not ip_valide(ip):
        return False
    try:
        return subprocess.run(["ping", "-c", "1", "-W", "1", ip],
                              capture_output=True, timeout=3).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def _ssh(ip, commande):
    """Lance une commande sur la machine et renvoie le texte affiché."""
    if not ip_valide(ip):
        raise ServeurInjoignable("adresse IP invalide")
    appel = [
        "ssh", "-i", Config.SSH_CLE,
        "-o", "BatchMode=yes",                    # jamais de question à l'écran
        "-o", "IdentitiesOnly=yes",
        "-o", f"ConnectTimeout={Config.SSH_DELAI}",
        "-o", "StrictHostKeyChecking=accept-new",  # accepte une nouvelle machine,
        "-o", f"UserKnownHostsFile={Config.SSH_HOTES_CONNUS}",  # refuse si sa clé change
        f"{Config.SSH_UTILISATEUR}@{ip}", commande,
    ]
    try:
        resultat = subprocess.run(appel, capture_output=True, text=True,
                                  timeout=Config.SSH_DELAI * 2)
    except (OSError, subprocess.TimeoutExpired) as erreur:
        raise ServeurInjoignable(str(erreur)) from erreur
    # 255 = la connexion SSH a échoué. Un autre code vient de la commande :
    # df renvoie 1 si un seul point manque, mais donne quand même les autres.
    if resultat.returncode == 255 or (resultat.returncode != 0 and not resultat.stdout):
        raise ServeurInjoignable(resultat.stderr.strip())
    return resultat.stdout


def lire_fstab(texte: str) -> list[dict]:
    """Extrait d'un fstab les partitions ext2, ext3, ext4 et vfat."""
    trouves = []
    for ligne in texte.splitlines():
        champs = ligne.split()
        if len(champs) < 3 or champs[0].startswith("#"):
            continue
        device, point, fs = champs[:3]
        if fs in TYPES_SUIVIS and POINT_ACCEPTE.fullmatch(point):
            trouves.append({"point": point, "fs": fs, "device": device})
    return trouves


def lire_df(texte: str, points: list[str]) -> list[dict]:
    """Extrait de « df -k » les blocs totaux, utilisés et libres des points demandés."""
    par_point = {}
    for ligne in texte.splitlines()[1:]:  # la 1re ligne est le titre des colonnes
        champs = ligne.split(None, 5)
        if len(champs) == 6 and champs[1].isdigit():
            total, utilises, libres = (int(c) for c in champs[1:4])
            par_point[champs[5]] = {
                "total": total, "utilises": utilises, "libres": libres,
                "pct_utilises": round(utilises / total * 100, 1) if total else 0.0,
                "pct_libres": round(libres / total * 100, 1) if total else 0.0,
            }
    # Un point absent du résultat n'est pas monté sur la machine.
    return [{"point": p, **par_point[p]} for p in points if p in par_point]


def montages_disponibles(ip: str) -> list[dict]:
    """Liste les partitions déclarées dans /etc/fstab de la machine."""
    return lire_fstab(_ssh(ip, "cat /etc/fstab"))


def statistiques(ip: str, points: list[str]) -> list[dict]:
    """Renvoie l'occupation de chaque point de montage demandé."""
    acceptes = [p for p in points if POINT_ACCEPTE.fullmatch(p)]
    if not acceptes:
        return []
    return lire_df(_ssh(ip, "df -k " + " ".join(acceptes)), acceptes)
