"""Modèle Serveur : une machine supervisée (nom + adresse IP)."""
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
        """Renvoie tous les serveurs."""
        return Serveur.query.all()

    @staticmethod
    def existe(nom):
        """Vrai si un serveur de ce nom existe déjà."""
        return db.session.query(Serveur).filter_by(nom=nom).first() is not None

    @staticmethod
    def ip_existe(ip):
        """Vrai si une machine utilise déjà cette adresse IP."""
        return db.session.query(Serveur).filter_by(ip=ip).first() is not None
