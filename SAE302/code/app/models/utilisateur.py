"""Comptes de l'application."""
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, ForeignKey
from app import db


class Utilisateur(db.Model):
    __tablename__ = "utilisateurs"

    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    mot_de_passe: Mapped[str] = mapped_column(String(255), nullable=False)  # haché
    role_id: Mapped[int] = mapped_column(ForeignKey("roles.id"), nullable=False)

    @staticmethod
    def liste():
        return Utilisateur.query.all()

    @staticmethod
    def existe(nom):
        return db.session.query(Utilisateur).filter_by(nom=nom).first() is not None

    @staticmethod
    def nb_admins():
        """Nombre de comptes ayant le privilège d'administration (garde-fou du dernier admin)."""
        # À compléter avec la vraie règle de privilège (bonus G1).
        return Utilisateur.query.count()
