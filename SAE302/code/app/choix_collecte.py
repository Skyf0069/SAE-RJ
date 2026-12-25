"""Donne le module de collecte choisi dans la configuration (STATS_COLLECTE).

Tous les modules de collecte ont les mêmes fonctions (le « contrat ») :
ip_valide, ping, montages_disponibles, statistiques, ServeurInjoignable.
Changer de collecte ne demande donc aucun changement dans les pages.
"""
from importlib import import_module

from flask import current_app


def collecte():
    """Renvoie le module app.<STATS_COLLECTE>."""
    return import_module("app." + current_app.config["COLLECTE"])
