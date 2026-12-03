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

    @app.cli.command("seed-lugares")
    def seed_lugares_cmd():
        """Popula o banco de dados com os 6 reinos e lugares iniciais."""
        from app.models import Lugar
        from seeds import seed_lugares

        db.create_all()
        inseridos = seed_lugares()
        total = Lugar.query.count()
        click.echo(
            f"Seed de lugares concluído: {inseridos} inserido(s). Total no banco: {total}."
        )

    @app.cli.command("seed-personagens")
    def seed_personagens_cmd():
        """Popula o banco de dados com os 8 personagens originais."""
        from app.models import Personagem
        from seeds import seed_personagens

        db.create_all()
        inseridos = seed_personagens()
        total = Personagem.query.count()
        click.echo(
            f"Seed de personagens concluído: {inseridos} inserido(s). Total no banco: {total}."
        )
