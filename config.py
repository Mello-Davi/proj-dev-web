"""Classes de configuração da aplicação.

Cada ambiente (desenvolvimento, testes e produção) possui sua própria classe,
que pode ser passada para ``create_app`` em ``app/__init__.py``.
"""

import os

from dotenv import load_dotenv

# Carrega as variáveis definidas no arquivo .env (se existir) para os.environ.
load_dotenv()


class Config:
    """Configurações comuns a todos os ambientes."""

    SECRET_KEY = os.environ.get("SECRET_KEY", "chave-insegura-apenas-para-desenvolvimento")
    DEBUG = False
    TESTING = False


class DevelopmentConfig(Config):
    """Configurações para o ambiente de desenvolvimento local."""

    DEBUG = True


class TestingConfig(Config):
    """Configurações para a execução da suíte de testes automatizados."""

    TESTING = True
    # Desabilita a proteção CSRF para facilitar o envio de formulários nos testes.
    WTF_CSRF_ENABLED = False


class ProductionConfig(Config):
    """Configurações para o ambiente de produção."""

    DEBUG = False
