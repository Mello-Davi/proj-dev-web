"""Model SQLAlchemy para persistência dos personagens da Terra-média."""

from app.extensions import db


class Personagem(db.Model):
    """Representa um personagem da Terra-média."""

    __tablename__ = "personagens"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    apelido = db.Column(db.String(200))
    raca = db.Column(db.String(80), nullable=False)
    # Um personagem pode ter mais de uma categoria, separadas por espaço.
    categoria = db.Column(db.String(120), nullable=False)
    descricao = db.Column(db.Text)
    armas = db.Column(db.String(255))
    feitos_notaveis = db.Column(db.Text)
    citacao = db.Column(db.Text)
    imagem = db.Column(db.String(255))

    def __repr__(self):
        return f"<Personagem {self.id} - {self.nome} ({self.raca})>"
