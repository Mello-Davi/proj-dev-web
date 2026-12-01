from datetime import datetime, timezone

from app.extensions import db


def utc_now():
    return datetime.now(timezone.utc).replace(tzinfo=None)


class Mensagem(db.Model):
    __tablename__ = "mensagens"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    raca = db.Column(db.String(50), nullable=False)
    funcao = db.Column(db.String(50), nullable=False)
    mensagem = db.Column(db.Text, nullable=False)
    aceitou_termos = db.Column(db.Boolean, default=False, nullable=False)
    data_envio = db.Column(db.DateTime, default=utc_now, nullable=False)

    def __repr__(self):
        return f"<Mensagem {self.id} - {self.nome} ({self.email})>"