"""Formulário Flask-WTF para o Quiz da Terra-média."""

from flask_wtf import FlaskForm
from wtforms import RadioField, StringField, SubmitField
from wtforms.validators import DataRequired, Length


class QuizForm(FlaskForm):
    """Formulário com apelido do participante e 5 questões de múltipla escolha."""

    apelido = StringField(
        "Seu Nome ou Apelido",
        validators=[
            DataRequired(message="Informe seu nome ou apelido para o ranking."),
            Length(
                min=2,
                max=50,
                message="O apelido deve ter entre 2 e 50 caracteres.",
            ),
        ],
    )

    q1 = RadioField(
        "1. Qual hobbit foi escolhido no Conselho de Elrond como o Portador do Um Anel?",
        choices=[
            ("sam", "Samwise Gamgee"),
            ("frodo", "Frodo Bolseiro"),
            ("pippin", "Peregrin Tûk"),
            ("bilbo", "Bilbo Bolseiro"),
        ],
        validators=[DataRequired(message="Responda a esta pergunta.")],
    )

    q2 = RadioField(
        "2. Em qual refúgio élfico foi realizado o Conselho que definiu o destino do Anel?",
        choices=[
            ("valfenda", "Valfenda"),
            ("lothlorien", "Lothlórien"),
            ("portos", "Portos Cinzentos"),
            ("bosque", "Bosque das Trevas"),
        ],
        validators=[DataRequired(message="Responda a esta pergunta.")],
    )

    q3 = RadioField(
        "3. Qual é o nome de Gandalf no idioma élfico (Sindarin)?",
        choices=[
            ("mithrandir", "Mithrandir"),
            ("olorin", "Olórin"),
            ("curunir", "Curunír"),
            ("incanus", "Incánus"),
        ],
        validators=[DataRequired(message="Responda a esta pergunta.")],
    )

    q4 = RadioField(
        "4. Quantos membros compunham a Sociedade do Anel original?",
        choices=[
            ("7", "7 membros"),
            ("8", "8 membros"),
            ("9", "9 membros"),
            ("12", "12 membros"),
        ],
        validators=[DataRequired(message="Responda a esta pergunta.")],
    )

    q5 = RadioField(
        "5. Qual era o nome de nascença da criatura Gollum antes de ser corrompida pelo Um Anel?",
        choices=[
            ("deagol", "Déagol"),
            ("gollum", "Sméagol"),
            ("bandobras", "Bandobras"),
            ("gorbag", "Gorbag"),
        ],
        validators=[DataRequired(message="Responda a esta pergunta.")],
    )

    submit = SubmitField("Finalizar Quiz e Calcular Pontos")
