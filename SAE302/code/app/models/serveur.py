"""Serveurs supervisés."""
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from app import db


class Serveur(db.Model):
    __tablename__ = "serveurs"

    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    ip: Mapped[str] = mapped_column(String(45), unique=True, nullable=False)

    @staticmethod
    def liste():
        return Serveur.query.all()

    @staticmethod
    def existe(nom):
        return db.session.query(Serveur).filter_by(nom=nom).first() is not None
