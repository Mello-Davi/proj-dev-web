"""Blueprint com as rotas de reinos e lugares da Terra-média."""

from flask import Blueprint, current_app, render_template
from werkzeug.exceptions import NotFound

from app.models import Lugar

lugares_bp = Blueprint("lugares", __name__)


@lugares_bp.get("/lugares")
def listar():
    """Exibe a página de reinos e lugares com destaques do carrossel e listagem completa."""
    destaques = Lugar.query.filter_by(destaque_carrossel=True).all()
    todos_lugares = Lugar.query.all()

    current_app.logger.info(
        "Listagem de lugares acessada (%d total, %d no carrossel)",
        len(todos_lugares),
        len(destaques),
    )

    return render_template(
        "lugares.html",
        destaques=destaques,
        todos_lugares=todos_lugares,
    )


@lugares_bp.get("/lugares/<slug>")
def detalhes(slug):
    """Exibe os detalhes completos de um reino a partir do seu slug."""
    try:
        lugar = Lugar.query.filter_by(slug=slug).first_or_404()
    except NotFound:
        current_app.logger.warning("Lugar não encontrado para o slug: %s", slug)
        raise

    current_app.logger.info(
        "Detalhes do lugar '%s' acessados (slug=%s)",
        lugar.nome,
        slug,
    )

    return render_template("lugar_detalhes.html", lugar=lugar)
