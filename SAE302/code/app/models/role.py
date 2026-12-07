"""Rôles : chaque rôle a une somme de privilèges (1, 3, 7...)."""
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from app import db


class Role(db.Model):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(primary_key=True)   # 1, 2, 3
    nom: Mapped[str] = mapped_column(String(30), nullable=False)
    privileges: Mapped[int] = mapped_column(nullable=False, default=1)

    @staticmethod
    def liste():
        return Role.query.all()

    @staticmethod
    def a_privilege(role_id, n):
        """Vrai si le rôle possède le privilège n (ET bit à bit)."""
        role = db.session.get(Role, role_id)
        return bool(role and (role.privileges & n))
