"""Testes da configuração de logging."""

import logging
import re

from app import LOG_DATE_FORMAT, LOG_FORMAT, create_app
from config import DevelopmentConfig, ProductionConfig, TestingConfig


def test_log_de_inicializacao_e_emitido(caplog):
    with caplog.at_level(logging.DEBUG, logger="app"):
        create_app(TestingConfig)

    mensagens = [r.getMessage() for r in caplog.records]
    assert any("Aplicação inicializada" in m and "TestingConfig" in m for m in mensagens)


def test_formato_do_log_tem_data_hora_nivel_e_mensagem(app):
    handler = app.logger.handlers[0]
    registro = logging.LogRecord("app", logging.INFO, __file__, 1, "mensagem de teste", None, None)

    linha = handler.format(registro)

    assert re.fullmatch(
        r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} \[INFO\] app: mensagem de teste", linha
    )
    assert handler.formatter._fmt == LOG_FORMAT
    assert handler.formatter.datefmt == LOG_DATE_FORMAT


def test_nivel_de_log_por_ambiente(monkeypatch):
    # Produção exige uma SECRET_KEY real; aqui basta um valor qualquer.
    monkeypatch.setattr(ProductionConfig, "SECRET_KEY", "x" * 64)
    assert create_app(DevelopmentConfig).logger.level == logging.DEBUG
    assert create_app(ProductionConfig).logger.level == logging.INFO


def test_criar_varias_apps_nao_duplica_handlers():
    create_app(TestingConfig)
    app = create_app(TestingConfig)

    assert len(app.logger.handlers) == 1
