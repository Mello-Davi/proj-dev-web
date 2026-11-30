"""Blueprint do módulo de Quiz e Ranking."""

from flask import Blueprint, current_app, redirect, render_template, request, url_for

from app.extensions import db
from app.forms import QuizForm
from app.models import ResultadoQuiz

quiz_bp = Blueprint("quiz", __name__)

GABARITO = {
    "q1": "frodo",
    "q2": "valfenda",
    "q3": "mithrandir",
    "q4": "9",
    "q5": "gollum",
}


def calcular_titulo_honorario(pontuacao):
    """Define a patente honorária na Terra-média conforme o número de acertos."""
    if pontuacao == 5:
        return "Mago Branco dos Povos Livres"
    if pontuacao >= 3:
        return "Guardião Vigilante de Valfenda"
    return "Cidadão Honrado de Beirágua"


@quiz_bp.route("/quiz", methods=["GET", "POST"])
def quiz():
    """Renderiza o formulário do quiz e processa a correção e persistência via POST."""
    form = QuizForm()

    if form.validate_on_submit():
        respostas_usuario = {
            campo: getattr(form, campo).data for campo in GABARITO
        }
        pontuacao = sum(
            1
            for campo, resposta_correta in GABARITO.items()
            if respostas_usuario.get(campo) == resposta_correta
        )
        total_perguntas = len(GABARITO)
        percentual = round((pontuacao / total_perguntas) * 100, 1)
        titulo_honorario = calcular_titulo_honorario(pontuacao)

        resultado = ResultadoQuiz(
            apelido=form.apelido.data.strip(),
            pontuacao=pontuacao,
            total_perguntas=total_perguntas,
            percentual=percentual,
            titulo_honorario=titulo_honorario,
        )
        db.session.add(resultado)
        db.session.commit()

        current_app.logger.info(
            "Quiz submetido com sucesso (id=%s, pontuacao=%s/%s, titulo=%s)",
            resultado.id,
            pontuacao,
            total_perguntas,
            titulo_honorario,
        )
        return redirect(f"/quiz/resultado/{resultado.id}")

    if request.method == "POST":
        current_app.logger.info(
            "Submissão de quiz inválida; campos pendentes: %s",
            sorted(form.errors.keys()),
        )

    return render_template("quiz.html", form=form)
