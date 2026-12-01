from flask_wtf import FlaskForm
from wtforms import (
    BooleanField,
    RadioField,
    SelectField,
    StringField,
    SubmitField,
    TextAreaField,
)
from wtforms.validators import DataRequired, Email, Length


class ContatoForm(FlaskForm):
    nome = StringField(
        "Nome",
        validators=[
            DataRequired(message="O nome é obrigatório."),
            Length(min=2, max=100, message="O nome deve ter entre 2 e 100 caracteres."),
        ],
    )
    email = StringField(
        "E-mail",
        validators=[
            DataRequired(message="O e-mail é obrigatório."),
            Email(message="Informe um endereço de e-mail válido."),
        ],
    )
    raca = SelectField(
        "Raça",
        choices=[
            ("Hobbits", "Hobbits"),
            ("Elfos", "Elfos"),
            ("Humanos", "Humanos"),
            ("Anões", "Anões"),
            ("Dúnedain", "Dúnedain"),
        ],
        validators=[DataRequired(message="Selecione uma raça.")],
    )
    funcao = RadioField(
        "Função",
        choices=[
            ("Combate", "Combate"),
            ("Arquearia", "Arquearia"),
            ("Erudição/Cura", "Erudição/Cura"),
        ],
        validators=[DataRequired(message="Selecione uma função.")],
    )
    mensagem = TextAreaField(
        "Mensagem",
        validators=[
            DataRequired(message="A mensagem é obrigatória."),
            Length(
                min=10,
                max=2000,
                message="A mensagem deve ter entre 10 e 2000 caracteres.",
            ),
        ],
    )
    termos = BooleanField(
        "Aceito os termos do juramento",
        validators=[DataRequired(message="Você deve aceitar os termos do juramento.")],
    )
    submit = SubmitField("Enviar Mensagem")