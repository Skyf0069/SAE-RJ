"""Regroupe les modèles pour qu'ils soient connus de SQLAlchemy."""
from app.models.privilege import Privilege
from app.models.role import Role
from app.models.utilisateur import Utilisateur
from app.models.serveur import Serveur
from app.models.montage import MontageSuivi

__all__ = ["Privilege", "Role", "Utilisateur", "Serveur", "MontageSuivi"]
