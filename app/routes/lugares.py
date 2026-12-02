"""Blueprint com as rotas de reinos e lugares da Terra-média."""

from flask import Blueprint, current_app, render_template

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
