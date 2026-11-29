"""Extensões Flask compartilhadas pela aplicação.

As extensões são instanciadas aqui sem vínculo com uma aplicação e só são
associadas a ela dentro de ``create_app`` (via ``init_app``). Isso evita
importações circulares e permite importar ``db`` em qualquer módulo
(``from app.extensions import db``).
"""

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
