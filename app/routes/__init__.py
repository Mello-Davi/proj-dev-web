"""Blueprints (rotas) da aplicação."""

from app.routes.contatos import contatos_bp
from app.routes.home import home_bp
from app.routes.lugares import lugares_bp
from app.routes.personagens import personagens_bp
from app.routes.quiz import quiz_bp

__all__ = ["contatos_bp", "home_bp", "lugares_bp", "personagens_bp", "quiz_bp"]
