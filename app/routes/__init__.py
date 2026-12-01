"""Blueprints (rotas) da aplicação."""

from app.routes.contatos import contatos_bp
from app.routes.home import home_bp

__all__ = ["contatos_bp", "home_bp"]
