"""Blocage temporaire après plusieurs échecs de connexion (force brute).

Les échecs sont gardés en mémoire : un redémarrage remet les compteurs à zéro.
"""
import time

ESSAIS_MAX = 5
DUREE_BLOCAGE = 5 * 60

_echecs = {}


def _recents(cle):
    """Garde seulement les échecs de moins de 5 minutes."""
    limite = time.monotonic() - DUREE_BLOCAGE
    restants = [t for t in _echecs.get(cle, []) if t > limite]
    if restants:
        _echecs[cle] = restants
    else:
        _echecs.pop(cle, None)
    return restants


def est_bloque(cle):
    """Vrai s'il y a eu trop d'échecs récents."""
    return len(_recents(cle)) >= ESSAIS_MAX


def noter_echec(cle):
    """Ajoute un échec."""
    _echecs[cle] = _recents(cle) + [time.monotonic()]


def oublier(cle):
    """Efface les échecs (connexion réussie)."""
    _echecs.pop(cle, None)
