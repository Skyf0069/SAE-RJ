"""Modèle MontageSuivi : un point de montage suivi sur un serveur."""
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, ForeignKey
from app import db


class MontageSuivi(db.Model):
    __tablename__ = "montages_suivis"

    id: Mapped[int] = mapped_column(primary_key=True)
    serveur_id: Mapped[int] = mapped_column(
        ForeignKey("serveurs.id", ondelete="CASCADE"), nullable=False)
    point: Mapped[str] = mapped_column(String(255), nullable=False)

    @staticmethod
    def de_serveur(serveur_id):
        """Renvoie les points de montage suivis d'un serveur donné."""
        return MontageSuivi.query.filter_by(serveur_id=serveur_id).all()
