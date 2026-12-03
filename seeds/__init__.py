"""Scripts de carga inicial (seed) do banco de dados."""

from seeds.lugares import seed_lugares
from seeds.personagens import seed_personagens

__all__ = ["seed_lugares", "seed_personagens"]
