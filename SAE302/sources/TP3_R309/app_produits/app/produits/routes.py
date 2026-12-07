"""Routes de l'application produits (blueprint)."""
from decimal import Decimal, InvalidOperation

from flask import Blueprint, render_template, request, redirect, url_for

from app.models.produit import Produit

# les templates sont dans app/templates (relatif à ce fichier)
produits_bp = Blueprint('produits', __name__, template_folder='../templates')


@produits_bp.route('/')
def index():
    return render_template('index.html', produits=Produit.liste())


@produits_bp.route('/add_data')
def add_data():
    return render_template('add.html')


@produits_bp.route('/add', methods=['POST'])
def add():
    reference = request.form.get('reference', '').strip()
    designation = request.form.get('designation', '').strip()
    try:
        prix = Decimal(request.form.get('prix', '').strip().replace(',', '.'))
    except InvalidOperation:
        prix = None

    valide = (0 < len(reference) <= 10
              and 0 < len(designation) <= 50
              and prix is not None and prix.is_finite() and prix >= 0
              and not Produit.existe(reference))
    if valide:
        Produit.ajoute_produit(reference, designation, prix)
    return redirect(url_for('produits.index'))


@produits_bp.route('/delete/<reference>')
def delete(reference):
    if Produit.existe(reference):
        Produit.supprime_produit(reference)
    return redirect(url_for('produits.index'))
