"""Modèle Serveur : une machine supervisée (nom + adresse IP)."""
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from app import db
from app.models.montage import MontageSuivi


class Serveur(db.Model):
    __tablename__ = "serveurs"

    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    ip: Mapped[str] = mapped_column(String(45), unique=True, nullable=False)

    @staticmethod
    def liste():
        """Renvoie toutes les machines, par ordre alphabétique."""
        return Serveur.query.order_by(Serveur.nom).all()

    @staticmethod
    def existe(nom):
        """Vrai si une machine de ce nom existe déjà."""
        return Serveur.query.filter_by(nom=nom).first() is not None

    @staticmethod
    def par_ip(ip):
        """Renvoie la machine qui utilise cette adresse, ou None."""
        return Serveur.query.filter_by(ip=ip).first()

    @staticmethod
    def ajoute(nom, ip):
        """Enregistre une nouvelle machine (données déjà vérifiées)."""
        serveur = Serveur(nom=nom, ip=ip)
        db.session.add(serveur)
        db.session.commit()
        return serveur

    def change_ip(self, ip):
        """Remplace l'adresse IP de la machine."""
        self.ip = ip
        db.session.commit()

    def supprime(self):
        """Efface la machine et ses points de montage suivis."""
        MontageSuivi.query.filter_by(serveur_id=self.id).delete()
        db.session.delete(self)
        db.session.commit()
