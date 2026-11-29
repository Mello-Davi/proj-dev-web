"""Pacote principal da aplicação Jornada pela Terra-média.

Implementa o padrão Application Factory: a aplicação Flask é criada pela
função ``create_app``, que recebe a classe de configuração desejada. Isso
permite instanciar a aplicação com configurações distintas (desenvolvimento,
testes e produção) e facilita a escrita de testes automatizados.
"""

from flask import Flask

from config import DevelopmentConfig


def create_app(config_class=DevelopmentConfig):
    """Cria e configura uma instância da aplicação Flask.

    :param config_class: classe de configuração definida em ``config.py``.
    :return: instância configurada de ``Flask``.
    """
    app = Flask(__name__)
    app.config.from_object(config_class)

    return app
