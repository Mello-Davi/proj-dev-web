"""Pacote principal da aplicação Jornada pela Terra-média.

Implementa o padrão Application Factory: a aplicação Flask é criada pela
função ``create_app``, que recebe a classe de configuração desejada. Isso
permite instanciar a aplicação com configurações distintas (desenvolvimento,
testes e produção) e facilita a escrita de testes automatizados.
"""
import logging
import os

from dotenv import load_dotenv
from flask import Flask
from sqlalchemy.engine import make_url

from app import models  # noqa: F401
from app.cli import register_commands
from app.extensions import db
from app.routes import contatos_bp, home_bp, lugares_bp, personagens_bp, quiz_bp
from app.templating import register_template_helpers
from config import CHAVES_INSEGURAS, DevelopmentConfig

LOG_FORMAT = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
LOG_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def configure_logging(app):
    """Configura o logging centralizado em ``app.logger``.

    Os logs são enviados ao console com data, hora, nível e mensagem. O nível
    mínimo vem de ``LOG_LEVEL`` na configuração (DEBUG em desenvolvimento).
    """
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter(LOG_FORMAT, datefmt=LOG_DATE_FORMAT))

    # O logger é compartilhado entre as instâncias da aplicação (mesmo nome),
    # então os handlers anteriores são substituídos para evitar logs duplicados.
    app.logger.handlers.clear()
    app.logger.addHandler(handler)
    app.logger.setLevel(app.config["LOG_LEVEL"])


def validate_config(app):
    """Impede iniciar em produção com ``SECRET_KEY`` ausente ou de exemplo.

    Em desenvolvimento e testes qualquer valor é aceito. Nos demais ambientes,
    uma chave previsível permitiria forjar sessões e tokens CSRF.
    """
    if app.debug or app.testing:
        return

    chave = app.config.get("SECRET_KEY")
    if not chave or chave in CHAVES_INSEGURAS:
        raise RuntimeError(
            "SECRET_KEY não definida ou insegura. Defina uma chave secreta real "
            "no ambiente ou no arquivo .env. Para gerar uma: "
            'python -c "import secrets; print(secrets.token_hex(32))"'
        )


def create_app(config_class=DevelopmentConfig):
    """Cria e configura uma instância da aplicação Flask.

    :param config_class: classe de configuração definida em ``config.py``.
    :return: instância configurada de ``Flask``.
    """
    # Carrega as variáveis do arquivo .env (se existir) antes de qualquer
    # leitura de configuração. Variáveis já definidas no ambiente têm
    # prioridade sobre as do arquivo.
    load_dotenv()

    app = Flask(__name__)
    app.config.from_object(config_class)
    validate_config(app)

    configure_logging(app)

    # Garante que a pasta `instance/` (onde fica o SQLite) exista.
    os.makedirs(app.instance_path, exist_ok=True)

    db.init_app(app)
    register_commands(app)
    register_template_helpers(app)
    app.register_blueprint(home_bp)
    app.register_blueprint(contatos_bp)
    app.register_blueprint(lugares_bp)
    app.register_blueprint(personagens_bp)
    app.register_blueprint(quiz_bp)

    # A senha (se houver) é ocultada para não vazar credenciais nos logs.
    database = make_url(app.config["SQLALCHEMY_DATABASE_URI"]).render_as_string(
        hide_password=True
    )
    app.logger.info(
        "Aplicação inicializada (configuração=%s, debug=%s)",
        config_class.__name__,
        app.debug,
    )
    app.logger.debug("Banco de dados: %s", database)
    app.logger.debug("Pasta de instância: %s", app.instance_path)

    return app
