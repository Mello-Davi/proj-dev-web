"""Models do banco de dados da aplicação."""

from app.models.lugar import Lugar
from app.models.mensagem import Mensagem
from app.models.personagem import Personagem
from app.models.resultado_quiz import ResultadoQuiz

__all__ = ["Lugar", "Mensagem", "Personagem", "ResultadoQuiz"]
