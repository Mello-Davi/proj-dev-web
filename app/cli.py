"""Comandos de linha de comando (CLI) da aplicação."""

import click

from app.extensions import db


def register_commands(app):
    """Registra os comandos personalizados na aplicação Flask."""

    @app.cli.command("db-create")
    def db_create():
        """Cria as tabelas do banco de dados (equivale a ``db.create_all()``)."""
        db.create_all()
        click.echo(f"Banco de dados pronto em: {db.engine.url}")
