"""Blueprints (rotas) da aplicação."""

from app.routes.home import home_bp
from app.routes.quiz import quiz_bp

__all__ = ["home_bp", "quiz_bp"]
