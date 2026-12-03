"""Ponto de entrada para executar a aplicação localmente.

Uso: ``python run.py`` (servidor disponível em http://localhost:5000).
"""

from app import create_app
from config import DevelopmentConfig

app = create_app(DevelopmentConfig)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
