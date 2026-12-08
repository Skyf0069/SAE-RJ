"""Modèle Utilisateur : les comptes qui se connectent à l'application."""
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, ForeignKey
from werkzeug.security import generate_password_hash, check_password_hash
from app import db


class Utilisateur(db.Model):
    __tablename__ = "utilisateurs"

    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    mot_de_passe: Mapped[str] = mapped_column(String(255), nullable=False)
    role_id: Mapped[int] = mapped_column(ForeignKey("roles.id"), nullable=False)

    @staticmethod
    def liste():
        """Renvoie tous les utilisateurs."""
        return Utilisateur.query.all()

    def definir_mot_de_passe(self, en_clair):
        """Range le mot de passe sous forme hachée (jamais en clair)."""
        self.mot_de_passe = generate_password_hash(en_clair)

    def verifie_mot_de_passe(self, en_clair):
        """Vrai si le mot de passe saisi correspond au haché enregistré."""
        return check_password_hash(self.mot_de_passe, en_clair)

    @staticmethod
    def par_nom(nom):
        """Renvoie l'utilisateur portant ce nom, ou None."""
        return db.session.query(Utilisateur).filter_by(nom=nom).first()

    @staticmethod
    def existe(nom):
        """Vrai si un utilisateur de ce nom existe déjà."""
        return db.session.query(Utilisateur).filter_by(nom=nom).first() is not None

    @staticmethod
    def nb_admins():
        """Nombre d'administrateurs (provisoire : compte tous les comptes pour l'instant)."""
        return Utilisateur.query.count()
