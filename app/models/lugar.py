"""Model SQLAlchemy para persistência dos reinos e lugares da Terra-média."""

from app.extensions import db


class Lugar(db.Model):
    """Representa um reino ou região da Terra-média."""

    __tablename__ = "lugares"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    slug = db.Column(db.String(120), unique=True, index=True, nullable=False)
    regiao = db.Column(db.String(120))
    descricao = db.Column(db.Text)
    vilas_ou_capital = db.Column(db.String(200))
    governo_ou_lider = db.Column(db.String(200))
    marco_historico = db.Column(db.Text)
    destaque_carrossel = db.Column(db.Boolean, default=False, nullable=False)
    legenda_carrossel = db.Column(db.String(255))
    imagem = db.Column(db.String(255))

    def __repr__(self):
        return f"<Lugar {self.id} - {self.nome} ({self.slug})>"
