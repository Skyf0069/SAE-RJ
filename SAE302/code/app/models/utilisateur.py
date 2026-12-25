"""Modèle Utilisateur : les comptes qui se connectent à l'application."""
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, ForeignKey
from werkzeug.security import generate_password_hash, check_password_hash
from app import db
from app.models.role import Role

PRIVILEGE_ADMINISTRATION = 4
LONGUEUR_MINI = 8


class Utilisateur(db.Model):
    __tablename__ = "utilisateurs"

    id: Mapped[int] = mapped_column(primary_key=True)
    identifiant: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    nom: Mapped[str] = mapped_column(String(60), nullable=False)
    mot_de_passe: Mapped[str] = mapped_column(String(255), nullable=False)
    role_id: Mapped[int] = mapped_column(ForeignKey("roles.id"), nullable=False)

    @staticmethod
    def liste():
        """Renvoie tous les utilisateurs, par ordre alphabétique."""
        return Utilisateur.query.order_by(Utilisateur.identifiant).all()

    @staticmethod
    def par_identifiant(identifiant):
        """Renvoie l'utilisateur portant cet identifiant, ou None."""
        return Utilisateur.query.filter_by(identifiant=identifiant).first()

    @staticmethod
    def existe(identifiant):
        """Vrai si un utilisateur avec cet identifiant existe déjà."""
        return Utilisateur.par_identifiant(identifiant) is not None

    @staticmethod
    def nb_admins():
        """Nombre de comptes dont le rôle contient le privilège 4."""
        return sum(1 for u in Utilisateur.query.all() if u.est_admin())

    @staticmethod
    def probleme_mot_de_passe(en_clair):
        """Renvoie la raison du refus d'un mot de passe, ou None s'il convient."""
        if len(en_clair) < LONGUEUR_MINI:
            return f"Le mot de passe doit faire au moins {LONGUEUR_MINI} caractères."
        return None

    @staticmethod
    def ajoute(identifiant, nom, mot_de_passe, role_id):
        """Enregistre un nouveau compte (données déjà vérifiées)."""
        u = Utilisateur(identifiant=identifiant, nom=nom, role_id=role_id)
        u.definir_mot_de_passe(mot_de_passe)
        db.session.add(u)
        db.session.commit()
        return u

    def supprime(self):
        """Efface ce compte."""
        db.session.delete(self)
        db.session.commit()

    def definir_mot_de_passe(self, en_clair):
        """Range le mot de passe sous forme hachée (jamais en clair)."""
        self.mot_de_passe = generate_password_hash(en_clair)

    def verifie_mot_de_passe(self, en_clair):
        """Vrai si le mot de passe saisi correspond au haché enregistré."""
        return check_password_hash(self.mot_de_passe, en_clair)

    def est_admin(self):
        """Vrai si le rôle de ce compte a le privilège d'administration."""
        return Role.a_privilege(self.role_id, PRIVILEGE_ADMINISTRATION)

    def est_dernier_admin(self):
        """Vrai si ce compte est le seul administrateur restant."""
        return self.est_admin() and Utilisateur.nb_admins() <= 1
