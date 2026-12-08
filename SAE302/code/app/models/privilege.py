"""Modèle Privilege : un droit de base (valeurs 1, 2, 4, combinables)."""
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from app import db


class Privilege(db.Model):
    __tablename__ = "privileges"

    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(String(50), nullable=False)

    @staticmethod
    def liste():
        """Renvoie tous les privilèges."""
        return Privilege.query.all()
