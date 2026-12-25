"""Lance l'application LINRJ.

En développement : python run.py
En production    : gunicorn run:app (voir installation/application/)
"""
import os

from app import create_app
from config import Config

app = create_app(Config)

if __name__ == "__main__":
    app.run(debug=os.environ.get("STATS_DEBUG") == "1")
