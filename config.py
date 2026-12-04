"""Classes de configuração da aplicação.

Cada ambiente (desenvolvimento, testes e produção) possui sua própria classe,
que pode ser passada para ``create_app`` em ``app/__init__.py``.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

# O .env fica na raiz do projeto. O caminho é absoluto porque, em produção, o
# servidor WSGI não executa a partir dessa pasta e a busca padrão do dotenv
# (pelo diretório de trabalho) não o encontraria.
ARQUIVO_ENV = Path(__file__).resolve().parent / ".env"

# Carrega as variáveis definidas no arquivo .env (se existir) para os.environ.
load_dotenv(ARQUIVO_ENV)

# Valor usado apenas em desenvolvimento e testes quando SECRET_KEY não é definida.
CHAVE_PADRAO_DESENVOLVIMENTO = "chave-insegura-apenas-para-desenvolvimento"

# Valores conhecidos que nunca devem ser usados em produção.
CHAVES_INSEGURAS = frozenset({CHAVE_PADRAO_DESENVOLVIMENTO, "troque-por-uma-chave-secreta"})


class Config:
    """Configurações comuns a todos os ambientes."""

    SECRET_KEY = os.environ.get("SECRET_KEY", CHAVE_PADRAO_DESENVOLVIMENTO)
    DEBUG = False
    TESTING = False

    # URI do banco de dados. Caminhos relativos do SQLite são resolvidos pelo
    # Flask-SQLAlchemy dentro da pasta `instance/` da aplicação.
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///terramedia.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Nível mínimo dos logs da aplicação (DEBUG, INFO, WARNING, ERROR...).
    LOG_LEVEL = "INFO"


class DevelopmentConfig(Config):
    """Configurações para o ambiente de desenvolvimento local."""

    DEBUG = True
    LOG_LEVEL = "DEBUG"


class TestingConfig(Config):
    """Configurações para a execução da suíte de testes automatizados."""

    TESTING = True
    LOG_LEVEL = "DEBUG"
    # Banco em memória: os testes não tocam no arquivo SQLite local.
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    # Desabilita a proteção CSRF para facilitar o envio de formulários nos testes.
    WTF_CSRF_ENABLED = False


class ProductionConfig(Config):
    """Configurações para o ambiente de produção.

    Diferente dos demais ambientes, não há valor padrão para ``SECRET_KEY``:
    ela precisa ser definida no ambiente ou no arquivo ``.env``. A validação é
    feita por ``create_app``, que recusa iniciar sem uma chave segura.
    """

    DEBUG = False
    LOG_LEVEL = "INFO"
    SECRET_KEY = os.environ.get("SECRET_KEY")
