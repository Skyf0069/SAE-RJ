"""Configuration de l'application."""


class Config:
    # Utilisateur MariaDB : qamu (mot de passe : qamu)
    SQLALCHEMY_DATABASE_URI = \
        'mariadb+mariadbconnector://qamu:qamu@localhost/produits'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_pre_ping': True,
        'pool_recycle': 3600,
        'pool_size': 10,
    }
