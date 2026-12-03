from flask import Blueprint, current_app, flash, redirect, render_template, url_for

from app.extensions import db
from app.forms import ContatoForm
from app.models.mensagem import Mensagem

contatos_bp = Blueprint("contato", __name__)


@contatos_bp.route("/contato", methods=["GET", "POST"])
def contato():
    form = ContatoForm()

    if form.validate_on_submit():
        nova_mensagem = Mensagem(
            nome=form.nome.data.strip(),
            email=form.email.data.strip(),
            raca=form.raca.data,
            funcao=form.funcao.data,
            mensagem=form.mensagem.data.strip(),
            aceitou_termos=bool(form.termos.data),
        )
        db.session.add(nova_mensagem)
        db.session.commit()

        current_app.logger.info(
            f"Nova mensagem recebida de raca {form.raca.data} (ID: {nova_mensagem.id})"
        )
        flash(
            f"Mensagem enviada com sucesso! Obrigado por nos contatar, {nova_mensagem.nome}.",
            "success",
        )
        return redirect(url_for("contato.contato"))

    return render_template("contato.html", form=form)