"""Garante que cada aplicação de teste usa um banco em memória independente."""

from sqlalchemy import inspect, text

from app import create_app
from app.extensions import db
from config import TestingConfig


def test_bancos_em_memoria_sao_independentes():
    app_a = create_app(TestingConfig)
    app_b = create_app(TestingConfig)

    with app_a.app_context():
        db.session.execute(text("CREATE TABLE temporaria (id INTEGER PRIMARY KEY)"))
        assert "temporaria" in inspect(db.engine).get_table_names()

    with app_b.app_context():
        assert "temporaria" not in inspect(db.engine).get_table_names()


def test_fixture_app_comeca_com_banco_vazio(app, db):
    tabelas = inspect(db.engine).get_table_names()
    assert tabelas == sorted(db.metadata.tables.keys())
    for tabela in tabelas:
        contagem = db.session.execute(text(f"SELECT COUNT(*) FROM {tabela}")).scalar()
        assert contagem == 0
