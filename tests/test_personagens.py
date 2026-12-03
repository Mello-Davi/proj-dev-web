"""Testes automatizados do módulo de Personagens."""

import pytest

from app.models import Personagem
from seeds import seed_personagens


@pytest.fixture
def personagens_populados(db):
    """Popula o banco de teste com os 8 personagens originais."""
    seed_personagens()
    return Personagem.query.all()


def _nomes_exibidos(resposta, personagens):
    html = resposta.get_data(as_text=True)
    return {p.nome for p in personagens if f'alt="{p.nome}"' in html}


def test_seed_personagens_insere_oito_sem_duplicar(db):
    inseridos_primeira = seed_personagens()
    inseridos_segunda = seed_personagens()

    assert inseridos_primeira == 8
    assert inseridos_segunda == 0
    assert Personagem.query.count() == 8


def test_listar_personagens(client, personagens_populados):
    resposta = client.get("/personagens")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert len(_nomes_exibidos(resposta, personagens_populados)) == 8
    for p in personagens_populados:
        assert f'data-bs-target="#modalPersonagem{p.id}"' in html
        assert f'id="modalPersonagem{p.id}"' in html
    assert "/static/assets/img/aragorn.jpg" in html
    assert 'id="no-characters-found"' not in html


@pytest.mark.parametrize(
    "termo, esperado",
    [
        ("Aragorn", "Aragorn II Elessar"),
        ("Andúril", "Aragorn II Elessar"),
        ("Gandalf", "Gandalf, o Cinzento"),
        ("mithrandir", "Gandalf, o Cinzento"),
    ],
)
def test_buscar_personagem_por_nome(client, personagens_populados, termo, esperado):
    resposta = client.get("/personagens", query_string={"q": termo})

    assert resposta.status_code == 200
    assert _nomes_exibidos(resposta, personagens_populados) == {esperado}
    assert f'value="{termo}"' in resposta.get_data(as_text=True)


@pytest.mark.parametrize(
    "categoria, esperados",
    [
        ("elfos", {"Legolas Folhaverde", "Galadriel"}),
        ("magos", {"Gandalf, o Cinzento", "Saruman, o Branco"}),
        ("antagonistas", {"Sauron", "Saruman, o Branco"}),
    ],
)
def test_filtrar_personagens_por_categoria(
    client, personagens_populados, categoria, esperados
):
    resposta = client.get("/personagens", query_string={"categoria": categoria})

    assert resposta.status_code == 200
    assert _nomes_exibidos(resposta, personagens_populados) == esperados


def test_busca_combinada_com_categoria(client, personagens_populados):
    resposta = client.get("/personagens?categoria=elfos&q=arco")

    assert _nomes_exibidos(resposta, personagens_populados) == {"Legolas Folhaverde"}


def test_busca_sem_resultados(client, personagens_populados):
    resposta = client.get("/personagens?q=inexistente")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "Nenhum personagem encontrado" in html
    assert _nomes_exibidos(resposta, personagens_populados) == set()
