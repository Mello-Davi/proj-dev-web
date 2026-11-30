"""Model SQLAlchemy para persistência dos resultados do quiz."""

from datetime import datetime

from app.extensions import db


class ResultadoQuiz(db.Model):
    """Representa uma tentativa concluída no Quiz da Terra-média."""

    __tablename__ = "resultados_quiz"

    id = db.Column(db.Integer, primary_key=True)
    apelido = db.Column(db.String(50), nullable=False)
    pontuacao = db.Column(db.Integer, nullable=False)
    total_perguntas = db.Column(db.Integer, nullable=False, default=5)
    percentual = db.Column(db.Float, nullable=False, default=0.0)
    titulo_honorario = db.Column(db.String(100), nullable=False)
    data_envio = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def classe_badge(self):
        """Retorna a classe CSS do Bootstrap correspondente à pontuação obtida."""
        if self.pontuacao >= 5:
            return "bg-warning text-dark"
        if self.pontuacao >= 3:
            return "bg-success"
        return "bg-secondary"

    def icone_badge(self):
        """Retorna o ícone temático correspondente à pontuação obtida."""
        if self.pontuacao >= 5:
            return "🏆"
        if self.pontuacao >= 3:
            return "🏹"
        return "🍺"

    def __repr__(self):
        return (
            f"<ResultadoQuiz id={self.id} apelido={self.apelido!r} "
            f"pontuacao={self.pontuacao}/{self.total_perguntas}>"
        )
