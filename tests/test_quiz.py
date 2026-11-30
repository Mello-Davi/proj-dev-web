"""Suíte de testes automatizados para o módulo de Quiz e Ranking."""

from datetime import datetime, timedelta

import pytest

from app.models import ResultadoQuiz

RESPOSTAS_CORRETAS = {
    "apelido": "Mithrandir",
    "q1": "frodo",
    "q2": "valfenda",
    "q3": "mithrandir",
    "q4": "9",
    "q5": "gollum",
}


def test_carregamento_quiz(client):
    """GET /quiz deve carregar o formulário completo com status 200."""
    resposta = client.get("/quiz")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert "Desafio dos Povos Livres" in html
    assert 'name="apelido"' in html
    for campo in ("q1", "q2", "q3", "q4", "q5"):
        assert f'name="{campo}"' in html
    assert 'href="/ranking"' in html


def test_submissao_quiz_todas_corretas(client, db):
    """POST /quiz com 5 acertos salva no banco, pontua 5 e redireciona ao resultado."""
    resposta = client.post("/quiz", data=RESPOSTAS_CORRETAS)

    assert resposta.status_code == 302
    registros = ResultadoQuiz.query.all()
    assert len(registros) == 1

    registro = registros[0]
    assert registro.apelido == "Mithrandir"
    assert registro.pontuacao == 5
    assert registro.total_perguntas == 5
    assert registro.percentual == 100.0
    assert registro.titulo_honorario == "Mago Branco dos Povos Livres"
    assert registro.classe_badge() == "bg-warning text-dark"
    assert resposta.headers["Location"].endswith(f"/quiz/resultado/{registro.id}")

    resposta_resultado = client.get(resposta.headers["Location"])
    html_resultado = resposta_resultado.get_data(as_text=True)
    assert resposta_resultado.status_code == 200
    assert "Mithrandir" in html_resultado
    assert "Mago Branco dos Povos Livres" in html_resultado


@pytest.mark.parametrize(
    "acertos, titulo_esperado, classe_esperada",
    [
        (4, "Guardião Vigilante de Valfenda", "bg-success"),
        (3, "Guardião Vigilante de Valfenda", "bg-success"),
        (2, "Cidadão Honrado de Beirágua", "bg-secondary"),
        (0, "Cidadão Honrado de Beirágua", "bg-secondary"),
    ],
)
def test_submissao_quiz_faixas_de_pontuacao(
    client, db, acertos, titulo_esperado, classe_esperada
):
    """Valida o cálculo das demais faixas de pontuação e títulos honorários."""
    erradas = {
        "q1": "sam",
        "q2": "lothlorien",
        "q3": "curunir",
        "q4": "7",
        "q5": "deagol",
    }
    dados = {"apelido": "Aventureiro"}
    campos = ["q1", "q2", "q3", "q4", "q5"]
    for indice, campo in enumerate(campos):
        dados[campo] = (
            RESPOSTAS_CORRETAS[campo] if indice < acertos else erradas[campo]
        )

    resposta = client.post("/quiz", data=dados, follow_redirects=True)
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    registro = ResultadoQuiz.query.one()
    assert registro.pontuacao == acertos
    assert registro.titulo_honorario == titulo_esperado
    assert registro.classe_badge() == classe_esperada
    assert titulo_esperado in html


def test_submissao_quiz_incompleto(client, db):
    """POST /quiz com campos ausentes não grava registro e exibe mensagens de erro."""
    resposta = client.post(
        "/quiz",
        data={
            "apelido": "",
            "q1": "frodo",
        },
    )
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    assert ResultadoQuiz.query.count() == 0
    assert "Informe seu nome ou apelido para o ranking." in html
    assert "Responda a esta pergunta." in html


def test_pagina_resultado_existente_e_404(client, db):
    """GET /quiz/resultado/<id> exibe dados gravados ou retorna 404 se inexistente."""
    registro = ResultadoQuiz(
        apelido="Aragorn",
        pontuacao=4,
        total_perguntas=5,
        percentual=80.0,
        titulo_honorario="Guardião Vigilante de Valfenda",
    )
    db.session.add(registro)
    db.session.commit()

    resposta_ok = client.get(f"/quiz/resultado/{registro.id}")
    html = resposta_ok.get_data(as_text=True)

    assert resposta_ok.status_code == 200
    assert "Aragorn" in html
    assert "80%" in html
    assert "Guardião Vigilante de Valfenda" in html
    assert "Frodo Bolseiro foi o Portador do Anel" in html
    assert "Tentar Novamente" in html
    assert "Ver Ranking Geral" in html

    resposta_404 = client.get("/quiz/resultado/99999")
    assert resposta_404.status_code == 404


def test_pagina_ranking(client, db):
    """GET /ranking exibe mensagem quando vazio e ordena participantes por pontuação e data."""
    resposta_vazia = client.get("/ranking")
    assert resposta_vazia.status_code == 200
    assert "Nenhum quiz foi realizado ainda!" in resposta_vazia.get_data(as_text=True)

    base = datetime(2026, 11, 30, 10, 0, 0)
    participantes = [
        ResultadoQuiz(
            apelido="Pippin",
            pontuacao=2,
            total_perguntas=5,
            percentual=40.0,
            titulo_honorario="Cidadão Honrado de Beirágua",
            data_envio=base,
        ),
        ResultadoQuiz(
            apelido="Gandalf",
            pontuacao=5,
            total_perguntas=5,
            percentual=100.0,
            titulo_honorario="Mago Branco dos Povos Livres",
            data_envio=base + timedelta(minutes=10),
        ),
        ResultadoQuiz(
            apelido="Galadriel",
            pontuacao=5,
            total_perguntas=5,
            percentual=100.0,
            titulo_honorario="Mago Branco dos Povos Livres",
            data_envio=base + timedelta(minutes=2),
        ),
        ResultadoQuiz(
            apelido="Legolas",
            pontuacao=4,
            total_perguntas=5,
            percentual=80.0,
            titulo_honorario="Guardião Vigilante de Valfenda",
            data_envio=base + timedelta(minutes=5),
        ),
    ]
    db.session.add_all(participantes)
    db.session.commit()

    resposta = client.get("/ranking")
    html = resposta.get_data(as_text=True)

    assert resposta.status_code == 200
    pos_galadriel = html.index("Galadriel")
    pos_gandalf = html.index("Gandalf")
    pos_legolas = html.index("Legolas")
    pos_pippin = html.index("Pippin")

    # Pontuação descendente e, em caso de empate (5 pts), data de envio ascendente.
    assert pos_galadriel < pos_gandalf < pos_legolas < pos_pippin
