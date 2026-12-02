"""Testes automatizados do módulo de Reinos e Lugares."""

import pytest

from app.models import Lugar
from seeds import seed_lugares


@pytest.fixture
def lugares_populados(db):
    """Popula o banco de teste com os 6 reinos iniciais."""
    seed_lugares()
    return Lugar.query.all()


def test_seed_lugares_insere_seis_reinos_sem_duplicar(db):
    inseridos_primeira = seed_lugares()
    inseridos_segunda = seed_lugares()

    assert inseridos_primeira == 6
    assert inseridos_segunda == 0
    assert Lugar.query.count() == 6
    assert Lugar.query.filter_by(destaque_carrossel=True).count() == 3


def test_listar_lugares(client, lugares_populados):
    resposta = client.get("/lugares")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert 'id="carouselLugares"' in html
    assert html.count('class="carousel-item') == 3
    assert html.count('class="carousel-item active"') == 1
    assert 'id="accordionGeografia"' in html

    for nome in (
        "O Condado",
        "Valfenda (Imladris)",
        "Gondor (Minas Tirith)",
        "Rohan (Os Cavaleiros)",
        "Khazad-dûm (Moria)",
        "Mordor",
    ):
        assert nome in html

    assert 'href="/lugares/valfenda"' in html
    assert 'href="/lugares/o-condado"' in html


def test_detalhes_lugar_existente(client, lugares_populados):
    resposta = client.get("/lugares/valfenda")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "Valfenda (Imladris)" in html
    assert "Montanhas Sombrias" in html
    assert "Elrond Meio-Elfo" in html
    assert "Conselho de Elrond" in html
    assert "/static/assets/img/valfenda.jpg" in html
    assert 'href="/lugares"' in html


def test_detalhes_lugar_sem_imagem(client, lugares_populados):
    resposta = client.get("/lugares/rohan")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "Rohan (Os Cavaleiros)" in html
    assert "Théoden, Filho de Thengel" in html
    assert "Fosso de Helm (Hornburg)" in html
    assert "/static/None" not in html
    assert 'href="/lugares"' in html


def test_detalhes_lugar_inexistente_retorna_404(client, lugares_populados):
    resposta = client.get("/lugares/reino-inexistente")

    assert resposta.status_code == 404
