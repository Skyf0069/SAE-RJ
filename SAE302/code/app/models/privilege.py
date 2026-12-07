"""Privilèges (droits de base, combinables par ET bit à bit)."""
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from app import db


class Privilege(db.Model):
    __tablename__ = "privileges"

    id: Mapped[int] = mapped_column(primary_key=True)   # 1, 2, 4
    nom: Mapped[str] = mapped_column(String(50), nullable=False)

    @staticmethod
    def liste():
        return Privilege.query.all()
