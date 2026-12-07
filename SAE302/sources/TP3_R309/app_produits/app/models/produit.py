"""Modèle ORM de la table "produits"."""
from decimal import Decimal

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Numeric

from app import db


class Produit(db.Model):
    """Modèle ORM de la table "produits"."""
    __tablename__ = "produits"

    reference: Mapped[str] = mapped_column(String(10), primary_key=True)
    designation: Mapped[str] = mapped_column(String(50), nullable=False)
    prix: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)

    @staticmethod
    def liste():
        """Tous les produits."""
        return Produit.query.all()

    @staticmethod
    def existe(reference):
        """True si un produit porte cette référence."""
        return db.session.get(Produit, reference) is not None

    @staticmethod
    def ajoute_produit(reference, designation, prix):
        """Ajoute un produit (données supposées valides)."""
        db.session.add(Produit(reference=reference, designation=designation,
                               prix=prix))
        db.session.commit()

    @staticmethod
    def supprime_produit(reference):
        """Supprime le produit (référence supposée valide et existante)."""
        p = db.session.get(Produit, reference)
        db.session.delete(p)
        db.session.commit()

    @staticmethod
    def maj_produit(reference, designation, prix):
        """Met à jour un produit (données valides, référence existante)."""
        p = db.session.get(Produit, reference)
        p.designation = designation
        p.prix = prix
        db.session.commit()
