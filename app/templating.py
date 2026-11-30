"""Auxiliares para os templates Jinja2."""

from flask import current_app, url_for
from werkzeug.routing import BuildError


def url_ou_padrao(endpoint, padrao, **valores):
    """Gera a URL do ``endpoint`` com ``url_for`` ou devolve ``padrao``.

    As páginas do site são entregues por blueprints de módulos diferentes. Esta
    função permite que a navegação já referencie os endpoints definitivos
    (ex.: ``personagens.listar``) e continue funcionando enquanto algum deles
    ainda não está registrado: nesse caso, devolve o caminho ``padrao``.
    Quando o blueprint é registrado, o link passa a usar ``url_for`` sem
    nenhuma alteração nos templates.
    """
    try:
        return url_for(endpoint, **valores)
    except BuildError:
        current_app.logger.debug(
            "Endpoint '%s' não registrado; usando o caminho '%s'.", endpoint, padrao
        )
        return padrao


def register_template_helpers(app):
    """Disponibiliza os auxiliares como funções globais nos templates."""
    app.add_template_global(url_ou_padrao)
