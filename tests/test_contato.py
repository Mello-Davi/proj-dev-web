import pytest

from app import create_app
from app.extensions import db
from app.models.mensagem import Mensagem


class TestConfig:
    TESTING = True
    WTF_CSRF_ENABLED = False
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = "test-secret-key"
    LOG_LEVEL = "WARNING"


@pytest.fixture
def app():
    application = create_app(TestConfig)

    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


def test_carregamento_pagina_contato(client):
    response = client.get("/contato")
    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert "Fale Conosco" in html
    assert "Enviar Mensagem" in html


def test_envio_mensagem_sucesso_persistencia(client):
    payload = {
        "nome": "Aragorn",
        "email": "aragorn@gondor.me",
        "raca": "Dúnedain",
        "funcao": "Combate",
        "mensagem": "Por Frodo! Que este envio seja registrado nos anais da Sociedade.",
        "termos": "y",
    }

    response = client.post("/contato", data=payload, follow_redirects=False)
    assert response.status_code == 302
    assert "/contato" in (response.headers.get("Location") or "")

    follow = client.get(response.headers["Location"])
    html = follow.get_data(as_text=True)
    assert follow.status_code == 200
    assert "alert" in html

    assert Mensagem.query.count() == 1
    salva = Mensagem.query.first()
    assert salva.nome == "Aragorn"
    assert salva.email == "aragorn@gondor.me"
    assert salva.raca == "Dúnedain"
    assert salva.funcao == "Combate"


def test_envio_mensagem_invalida_sem_termos(client):
    payload = {
        "nome": "Boromir",
        "email": "email-invalido",
        "raca": "Humanos",
        "funcao": "Combate",
        "mensagem": "Curta",
        # "termos" omitido propositalmente
    }

    response = client.post("/contato", data=payload, follow_redirects=True)
    assert response.status_code == 200
    assert Mensagem.query.count() == 0

    html = response.get_data(as_text=True)
    assert "invalid-feedback" in html