"""Blueprint com as rotas dos personagens da Terra-média."""

from flask import Blueprint, current_app, render_template

from app.models import Personagem

personagens_bp = Blueprint("personagens", __name__)


@personagens_bp.get("/personagens")
def listar():
    """Exibe a galeria de personagens cadastrados no banco."""
    personagens = Personagem.query.all()

    current_app.logger.info(
        "Listagem de personagens acessada (%d encontrados)", len(personagens)
    )

    return render_template("personagens.html", personagens=personagens)
