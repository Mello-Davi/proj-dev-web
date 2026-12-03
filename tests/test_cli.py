"""Testes dos comandos de linha de comando usados no setup e no deploy."""

import pytest
from sqlalchemy import inspect

from app.models import Lugar, Personagem


@pytest.fixture
def runner(app):
    return app.test_cli_runner()


def _comando(app, nome):
    return app.cli.commands[nome]


def test_comandos_estao_registrados(app):
    assert {"db-create", "seed-personagens", "seed-lugares"} <= set(app.cli.commands)


def test_db_create_cria_as_tabelas_e_e_repetivel(app, runner):
    resultado = runner.invoke(_comando(app, "db-create"))

    assert resultado.exit_code == 0, resultado.output
    assert "Banco de dados pronto" in resultado.output
    assert {"personagens", "lugares", "mensagens", "resultados_quiz"} <= set(
        inspect(app.extensions["sqlalchemy"].engine).get_table_names()
    )
    # Executar de novo não falha nem apaga nada.
    assert runner.invoke(_comando(app, "db-create")).exit_code == 0


def test_seed_personagens_insere_8_e_nao_duplica(app, runner):
    primeiro = runner.invoke(_comando(app, "seed-personagens"))
    segundo = runner.invoke(_comando(app, "seed-personagens"))

    assert primeiro.exit_code == 0 and segundo.exit_code == 0
    assert "8 inserido(s). Total no banco: 8." in primeiro.output
    assert "0 inserido(s). Total no banco: 8." in segundo.output
    assert Personagem.query.count() == 8


def test_seed_lugares_insere_6_com_3_destaques_e_nao_duplica(app, runner):
    primeiro = runner.invoke(_comando(app, "seed-lugares"))
    segundo = runner.invoke(_comando(app, "seed-lugares"))

    assert "6 inserido(s). Total no banco: 6." in primeiro.output
    assert "0 inserido(s). Total no banco: 6." in segundo.output
    assert Lugar.query.count() == 6
    assert Lugar.query.filter_by(destaque_carrossel=True).count() == 3
