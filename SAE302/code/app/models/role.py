"""Modèle Role : un rôle porte une somme de privilèges (1, 3, 7...)."""
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from app import db


class Role(db.Model):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(String(30), nullable=False)
    privileges: Mapped[int] = mapped_column(nullable=False, default=1)

    @staticmethod
    def liste():
        """Renvoie tous les rôles."""
        return Role.query.order_by(Role.id).all()

    @staticmethod
    def a_privilege(role_id, n):
        """Vrai si ce rôle possède le privilège n (test bit à bit)."""
        role = db.session.get(Role, role_id)
        return bool(role and (role.privileges & n))
