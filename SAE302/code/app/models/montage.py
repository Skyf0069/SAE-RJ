"""Modèle MontageSuivi : un point de montage suivi sur une machine."""
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, ForeignKey, UniqueConstraint
from app import db


class MontageSuivi(db.Model):
    __tablename__ = "montages_suivis"
    # La base refuse elle-même le même point deux fois sur une machine.
    __table_args__ = (UniqueConstraint("serveur_id", "point"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    serveur_id: Mapped[int] = mapped_column(
        ForeignKey("serveurs.id", ondelete="CASCADE"), nullable=False)
    point: Mapped[str] = mapped_column(String(255), nullable=False)

    @staticmethod
    def de_serveur(serveur_id):
        """Renvoie les points de montage suivis d'une machine."""
        return (MontageSuivi.query.filter_by(serveur_id=serveur_id)
                .order_by(MontageSuivi.point).all())

    @staticmethod
    def ajoute(serveur_id, point):
        """Suit un point de montage ; ne fait rien s'il est déjà suivi."""
        if MontageSuivi.query.filter_by(serveur_id=serveur_id, point=point).first() is None:
            db.session.add(MontageSuivi(serveur_id=serveur_id, point=point))
            db.session.commit()

    @staticmethod
    def retire(serveur_id, montage_id):
        """Arrête de suivre un point ; ne fait rien s'il n'existe pas."""
        MontageSuivi.query.filter_by(serveur_id=serveur_id, id=montage_id).delete()
        db.session.commit()
