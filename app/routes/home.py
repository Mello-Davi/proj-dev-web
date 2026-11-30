"""Blueprint da página inicial."""

import importlib

from flask import Blueprint, current_app, render_template
from sqlalchemy import func
from sqlalchemy.exc import SQLAlchemyError

from app.extensions import db

home_bp = Blueprint("home", __name__)

# Estatística exibida na home -> nome da classe do model (em `app.models`).
ESTATISTICAS = {
    "personagens": "Personagem",
    "lugares": "Lugar",
    "tentativas_quiz": "ResultadoQuiz",
}


def _obter_modelo(nome):
    """Retorna o model ``nome`` de ``app.models`` ou ``None`` se não existir.

    Os models são entregues por módulos diferentes do projeto. Enquanto algum
    deles ainda não existe, a estatística correspondente vale 0 em vez de
    quebrar a página inicial.
    """
    try:
        modelos = importlib.import_module("app.models")
    except ModuleNotFoundError as erro:
        # Só ignora a ausência do pacote; erros dentro dele devem aparecer.
        if erro.name != "app.models":
            raise
        return None
    return getattr(modelos, nome, None)


def contar_registros(nome_modelo):
    """Conta os registros do model ``nome_modelo`` (0 se ele não existir)."""
    modelo = _obter_modelo(nome_modelo)
    if modelo is None:
        return 0

    try:
        return db.session.scalar(db.select(func.count()).select_from(modelo)) or 0
    except SQLAlchemyError as erro:
        # Ex.: tabela ainda não criada. A home continua funcionando.
        db.session.rollback()
        current_app.logger.warning(
            "Não foi possível contar '%s' (%s). As tabelas foram criadas? "
            "Use: flask --app run db-create",
            nome_modelo,
            type(erro).__name__,
        )
        return 0


@home_bp.get("/")
def index():
    """Exibe a página inicial com as estatísticas do banco de dados."""
    estatisticas = {
        chave: contar_registros(modelo) for chave, modelo in ESTATISTICAS.items()
    }
    current_app.logger.debug("Estatísticas da página inicial: %s", estatisticas)
    return render_template("index.html", estatisticas=estatisticas)
