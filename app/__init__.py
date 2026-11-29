"""Pacote principal da aplicação Jornada pela Terra-média.

Implementa o padrão Application Factory: a aplicação Flask é criada pela
função ``create_app``, que recebe a classe de configuração desejada. Isso
permite instanciar a aplicação com configurações distintas (desenvolvimento,
testes e produção) e facilita a escrita de testes automatizados.
"""

import os

from dotenv import load_dotenv
from flask import Flask

from app.cli import register_commands
from app.extensions import db
from config import DevelopmentConfig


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

    # Garante que a pasta `instance/` (onde fica o SQLite) exista.
    os.makedirs(app.instance_path, exist_ok=True)

    db.init_app(app)
    register_commands(app)

    return app
