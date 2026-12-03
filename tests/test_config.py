"""Testes das configurações por ambiente e do ponto de entrada de produção."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

from app import create_app
from config import (
    CHAVE_PADRAO_DESENVOLVIMENTO,
    DevelopmentConfig,
    ProductionConfig,
    TestingConfig,
)

RAIZ = Path(__file__).resolve().parent.parent


@pytest.mark.parametrize("config", [DevelopmentConfig, TestingConfig])
def test_desenvolvimento_e_testes_aceitam_a_chave_padrao(config):
    app = create_app(config)

    assert app.config["SECRET_KEY"]


@pytest.mark.parametrize(
    "chave",
    [None, "", CHAVE_PADRAO_DESENVOLVIMENTO, "troque-por-uma-chave-secreta"],
)
def test_producao_recusa_chave_ausente_ou_insegura(monkeypatch, chave):
    monkeypatch.setattr(ProductionConfig, "SECRET_KEY", chave)

    with pytest.raises(RuntimeError, match="SECRET_KEY"):
        create_app(ProductionConfig)


def test_producao_inicia_com_chave_real(monkeypatch):
    monkeypatch.setattr(ProductionConfig, "SECRET_KEY", "x" * 64)

    app = create_app(ProductionConfig)

    assert app.debug is False
    assert app.config["SECRET_KEY"] == "x" * 64


def test_producao_nao_tem_chave_padrao():
    assert ProductionConfig.SECRET_KEY != CHAVE_PADRAO_DESENVOLVIMENTO


def _importar_wsgi(secret_key):
    """Importa `wsgi.py` em um processo novo, como faz o servidor de produção."""
    ambiente = {**os.environ, "SECRET_KEY": secret_key, "DATABASE_URL": "sqlite:///:memory:"}
    return subprocess.run(
        [sys.executable, "-c", "import wsgi; print(type(wsgi.app).__name__)"],
        cwd=RAIZ,
        env=ambiente,
        capture_output=True,
        text=True,
        timeout=60,
    )


def test_wsgi_expoe_a_aplicacao_flask_com_chave_definida():
    resultado = _importar_wsgi("chave-de-teste-" + "a" * 32)

    assert resultado.returncode == 0, resultado.stderr
    assert resultado.stdout.strip().endswith("Flask")


def test_wsgi_falha_de_forma_clara_sem_chave():
    # Valor vazio simula a variável ausente e não é sobrescrito por um .env local.
    resultado = _importar_wsgi("")

    assert resultado.returncode != 0
    assert "SECRET_KEY" in resultado.stderr
