"""Blueprint com as rotas dos personagens da Terra-média."""

from flask import Blueprint, current_app, render_template, request
from sqlalchemy import or_

from app.models import Personagem

personagens_bp = Blueprint("personagens", __name__)


@personagens_bp.get("/personagens")
def listar():
    """Exibe a galeria de personagens, com busca textual e filtro por categoria."""
    termo = request.args.get("q", "").strip()
    categoria = request.args.get("categoria", "todos")

    consulta = Personagem.query

    if categoria != "todos":
        consulta = consulta.filter(Personagem.categoria.ilike(f"%{categoria}%"))

    if termo:
        busca = f"%{termo}%"
        consulta = consulta.filter(
            or_(
                Personagem.nome.ilike(busca),
                Personagem.apelido.ilike(busca),
                Personagem.armas.ilike(busca),
            )
        )
        current_app.logger.debug(
            "Busca de personagens: termo='%s', categoria=%s", termo, categoria
        )

    personagens = consulta.all()

    current_app.logger.info(
        "Listagem de personagens acessada (%d encontrados)", len(personagens)
    )

    return render_template(
        "personagens.html",
        personagens=personagens,
        termo=termo,
        categoria=categoria,
    )
