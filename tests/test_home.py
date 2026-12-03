"""Testes da rota inicial, do template base e das estatísticas dinâmicas."""

import logging
import re

import pytest
from flask import Blueprint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from app import create_app
from app.extensions import db
from app.routes import home
from config import TestingConfig


class _BaseTeste(DeclarativeBase):
    """Base separada do `db.Model`: não polui o metadata da aplicação."""


class ItemTeste(_BaseTeste):
    __tablename__ = "item_teste"
    id: Mapped[int] = mapped_column(primary_key=True)


class OutroItemTeste(_BaseTeste):
    __tablename__ = "outro_item_teste"
    id: Mapped[int] = mapped_column(primary_key=True)


class TerceiroItemTeste(_BaseTeste):
    __tablename__ = "terceiro_item_teste"
    id: Mapped[int] = mapped_column(primary_key=True)


def _estatisticas(html):
    return {
        chave: int(valor)
        for chave, valor in re.findall(r'data-estatistica="(\w+)">(\d+)<', html)
    }


@pytest.fixture
def html(client):
    return client.get("/").get_data(as_text=True)


# ---------------------------------------------------------------- rota e base


def test_home_responde_200(client):
    assert client.get("/").status_code == 200


def test_titulo_da_pagina(html):
    assert "<title>Minha Jornada pela Terra-média | Início</title>" in html


def test_navbar_rodape_e_botao_aparecem_uma_unica_vez(html):
    assert html.count("<nav ") == 1
    assert html.count("<footer ") == 1
    assert html.count('id="btn-back-to-top"') == 1


def test_link_inicio_fica_ativo_e_aponta_para_a_home(html):
    assert 'class="nav-link active" href="/"' in html
    assert 'class="navbar-brand d-flex align-items-center" href="/"' in html


def test_nao_ha_caminhos_relativos_do_trabalho_1(html):
    assert 'href="index.html"' not in html
    assert "pages/" not in html
    assert 'src="assets/' not in html
    assert 'href="css/' not in html


def test_todos_os_arquivos_estaticos_referenciados_respondem_200(client, html):
    urls = set(re.findall(r'(?:href|src)="(/static/[^"]+)"', html))

    assert "/static/css/style.css" in urls
    assert "/static/js/main.js" in urls
    assert len([u for u in urls if u.endswith(".jpg")]) == 3
    for url in urls:
        resposta = client.get(url)
        assert resposta.status_code == 200, url
        resposta.close()


# ------------------------------------------------------------------ navegação


def test_links_usam_caminho_padrao_enquanto_os_blueprints_nao_existem(html):
    for caminho in ("/personagens", "/lugares", "/quiz", "/contato"):
        assert f'href="{caminho}"' in html


def test_links_passam_a_usar_url_for_quando_o_endpoint_e_registrado(monkeypatch):
    bp = Blueprint("personagens", __name__)
    bp.add_url_rule("/galeria-de-herois", "listar", lambda: "ok")
    monkeypatch.setattr("app.personagens_bp", bp)

    app = create_app(TestingConfig)

    html = app.test_client().get("/").get_data(as_text=True)

    assert 'href="/galeria-de-herois"' in html
    assert 'href="/personagens"' not in html


# --------------------------------------------------------------- estatísticas


def test_estatisticas_valem_zero_sem_os_models(html):
    assert _estatisticas(html) == {"personagens": 0, "lugares": 0, "tentativas_quiz": 0}


def test_cada_card_reflete_a_contagem_do_seu_model(app, client, monkeypatch):
    _BaseTeste.metadata.create_all(db.engine)
    # Quantidades distintas para garantir que cada card lê o seu próprio model.
    db.session.add_all([ItemTeste() for _ in range(2)])
    db.session.add_all([OutroItemTeste() for _ in range(3)])
    db.session.add_all([TerceiroItemTeste() for _ in range(5)])
    db.session.commit()
    modelos = {
        "Personagem": ItemTeste,
        "Lugar": OutroItemTeste,
        "ResultadoQuiz": TerceiroItemTeste,
    }
    monkeypatch.setattr(home, "_obter_modelo", modelos.get)

    resultado = _estatisticas(client.get("/").get_data(as_text=True))

    assert resultado == {"personagens": 2, "lugares": 3, "tentativas_quiz": 5}


def test_home_continua_respondendo_se_a_tabela_nao_existir(client, monkeypatch, caplog):
    # O model existe, mas a tabela não foi criada.
    monkeypatch.setattr(home, "_obter_modelo", lambda nome: ItemTeste)

    with caplog.at_level(logging.WARNING, logger="app"):
        resposta = client.get("/")

    assert resposta.status_code == 200
    assert _estatisticas(resposta.get_data(as_text=True)) == {
        "personagens": 0,
        "lugares": 0,
        "tentativas_quiz": 0,
    }
    assert "db-create" in caplog.text


def test_obter_modelo_devolve_none_quando_app_models_nao_existe(monkeypatch):
    def modulo_ausente(nome):
        raise ModuleNotFoundError("pacote ainda não existe", name="app.models")

    monkeypatch.setattr(home.importlib, "import_module", modulo_ausente)

    assert home._obter_modelo("Personagem") is None


def test_obter_modelo_nao_esconde_erros_de_importacao_internos(monkeypatch):
    def importacao_quebrada(nome):
        raise ModuleNotFoundError("falta uma dependência", name="outro_pacote")

    monkeypatch.setattr(home.importlib, "import_module", importacao_quebrada)

    with pytest.raises(ModuleNotFoundError):
        home._obter_modelo("Personagem")
