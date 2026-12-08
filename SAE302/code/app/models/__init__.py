"""Rassemble les modèles pour que SQLAlchemy les connaisse tous."""
from app.models.privilege import Privilege
from app.models.role import Role
from app.models.utilisateur import Utilisateur
from app.models.serveur import Serveur
from app.models.montage import MontageSuivi

__all__ = ["Privilege", "Role", "Utilisateur", "Serveur", "MontageSuivi"]
