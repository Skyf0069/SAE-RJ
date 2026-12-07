#!/bin/env python3
"""TP3 - Partie 1 : Flask + SQLAlchemy (MariaDB), application "produits"."""
from decimal import Decimal, InvalidOperation

from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Numeric

app = Flask(__name__)

# Utilisateur MariaDB : qamu (mot de passe : qamu)
app.config['SQLALCHEMY_DATABASE_URI'] = \
    'mariadb+mariadbconnector://qamu:qamu@localhost/produits'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Produit(db.Model):
    """Modèle ORM de la table "produits"."""
    __tablename__ = "produits"

    reference: Mapped[str] = mapped_column(String(10), primary_key=True)
    designation: Mapped[str] = mapped_column(String(50), nullable=False)
    prix: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)


@app.route('/')
def index():
    """Affiche la table des produits."""
    produits = Produit.query.all()
    return render_template('index.html', produits=produits)


@app.route('/add_data')
def add_data():
    """Affiche le formulaire d'ajout d'un produit."""
    return render_template('add.html')


@app.route('/add', methods=['POST'])
def add():
    """Valide les données du formulaire, ajoute le produit, redirige."""
    reference = request.form.get('reference', '').strip()
    designation = request.form.get('designation', '').strip()
    try:
        prix = Decimal(request.form.get('prix', '').strip().replace(',', '.'))
    except InvalidOperation:
        prix = None

    valide = (0 < len(reference) <= 10
              and 0 < len(designation) <= 50
              and prix is not None and prix.is_finite() and prix >= 0
              and db.session.get(Produit, reference) is None)
    if valide:
        db.session.add(Produit(reference=reference, designation=designation,
                               prix=prix))
        db.session.commit()
    return redirect(url_for('index'))


@app.route('/delete/<reference>')
def delete(reference):
    """Supprime le produit de référence donnée, redirige vers '/'."""
    p = db.session.get(Produit, reference)
    if p is not None:
        db.session.delete(p)
        db.session.commit()
    return redirect(url_for('index'))


def main():
    with app.app_context():  # needed for database operations
        db.create_all()      # creates the database and tables
    app.run(debug=True)


if __name__ == '__main__':
    main()
