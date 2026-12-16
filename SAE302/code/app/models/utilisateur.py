"""Modèle Utilisateur : les comptes qui se connectent à l'application."""
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, ForeignKey
from werkzeug.security import generate_password_hash, check_password_hash
from app import db


class Utilisateur(db.Model):
    __tablename__ = "utilisateurs"

    id: Mapped[int] = mapped_column(primary_key=True)
    identifiant: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    nom: Mapped[str] = mapped_column(String(60), nullable=False)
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

    def est_admin(self):
        """Vrai si le rôle de ce compte a le privilège d'administration (bit 4)."""
        from app.models.role import Role
        return Role.a_privilege(self.role_id, 4)

    @staticmethod
    def par_identifiant(identifiant):
        """Renvoie l'utilisateur portant cet identifiant, ou None."""
        return db.session.query(Utilisateur).filter_by(identifiant=identifiant).first()

    @staticmethod
    def existe(identifiant):
        """Vrai si un utilisateur avec cet identifiant existe déjà."""
        return db.session.query(Utilisateur).filter_by(identifiant=identifiant).first() is not None

    @staticmethod
    def nb_admins():
        """Nombre de comptes administrateurs (rôle avec le privilège 4)."""
        from app.models.role import Role
        return sum(1 for u in Utilisateur.query.all()
                   if Role.a_privilege(u.role_id, 4))
