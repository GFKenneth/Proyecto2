"""Niveles de dificultad (datos puros)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Dificultad:
    nombre: str
    filas: int
    columnas: int
    minas: int


FACIL = Dificultad("Fácil", 9, 9, 10)
MEDIO = Dificultad("Medio", 16, 16, 40)
DIFICIL = Dificultad("Difícil", 16, 30, 99)
