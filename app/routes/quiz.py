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

EXPLICACOES_QUIZ = [
    {
        "numero": 1,
        "pergunta": "Qual hobbit foi escolhido no Conselho de Elrond como o Portador do Um Anel?",
        "resposta_correta": "Frodo Bolseiro",
        "explicacao": "Frodo Bolseiro foi o Portador do Anel incumbido da missão de destruí-lo no Monte da Perdição.",
    },
    {
        "numero": 2,
        "pergunta": "Em qual refúgio élfico foi realizado o Conselho que definiu o destino do Anel?",
        "resposta_correta": "Valfenda",
        "explicacao": "Valfenda (Imladris), governada pelo Mestre Elrond, foi o local sagrado onde a Sociedade foi formada.",
    },
    {
        "numero": 3,
        "pergunta": "Qual é o nome de Gandalf no idioma élfico (Sindarin)?",
        "resposta_correta": "Mithrandir",
        "explicacao": 'Mithrandir é o nome de Gandalf na língua dos elfos (Sindarin), significando "O Peregrino Cinzento".',
    },
    {
        "numero": 4,
        "pergunta": "Quantos membros compunham a Sociedade do Anel original?",
        "resposta_correta": "9 membros",
        "explicacao": "A Sociedade era formada por exatamente 9 companheiros, para rivalizar com os 9 Nazgûl.",
    },
    {
        "numero": 5,
        "pergunta": "Qual era o nome de nascença da criatura Gollum antes de ser corrompida pelo Um Anel?",
        "resposta_correta": "Sméagol",
        "explicacao": "Sméagol era o nome original da criatura antes de ser corrompida pela obsessão com o Um Anel.",
    },
]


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
        return redirect(url_for("quiz.resultado", id=resultado.id))

    if request.method == "POST":
        current_app.logger.info(
            "Submissão de quiz inválida; campos pendentes: %s",
            sorted(form.errors.keys()),
        )

    return render_template("quiz.html", form=form)


@quiz_bp.get("/quiz/resultado/<int:id>")
def resultado(id):
    """Exibe o desempenho detalhado de uma tentativa persistida no banco."""
    registro = db.get_or_404(ResultadoQuiz, id)
    current_app.logger.info(
        "Exibindo resultado do quiz (id=%s, pontuacao=%s/%s)",
        registro.id,
        registro.pontuacao,
        registro.total_perguntas,
    )
    return render_template(
        "resultado_quiz.html",
        resultado=registro,
        explicacoes=EXPLICACOES_QUIZ,
    )


@quiz_bp.get("/ranking")
def ranking():
    """Lista as 50 melhores pontuações registradas no quiz."""
    resultados = (
        ResultadoQuiz.query.order_by(
            ResultadoQuiz.pontuacao.desc(),
            ResultadoQuiz.data_envio.asc(),
        )
        .limit(50)
        .all()
    )
    current_app.logger.info(
        "Exibindo página de ranking (%s registros carregados)",
        len(resultados),
    )
    return render_template("ranking.html", resultados=resultados)
