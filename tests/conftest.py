"""Fixtures compartilhadas da suíte de testes."""

import pytest

from app import create_app
from app.extensions import db as _db
from config import TestingConfig


@pytest.fixture
def app():
    """Aplicação configurada para testes, com banco SQLite em memória limpo.

    Cada teste recebe uma nova instância (e, portanto, um novo banco em
    memória), garantindo isolamento total entre os testes.
    """
    app = create_app(TestingConfig)

    with app.app_context():
        _db.create_all()
        yield app
        _db.session.remove()
        _db.drop_all()


@pytest.fixture
def db(app):
    """Extensão ``db`` já vinculada à aplicação de teste (tabelas criadas)."""
    return _db


@pytest.fixture
def client(app):
    """Cliente HTTP de teste do Flask."""
    return app.test_client()
