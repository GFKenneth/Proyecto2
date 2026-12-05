"""Patrón Strategy: distintas formas de colocar las minas.

Responsable: Persona B.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from buscaminas.modelo.tablero import Tablero


class EstrategiaColocacion(ABC):
    @abstractmethod
    def colocar(self, tablero: Tablero, minas: int) -> None:
        """Marca `minas` casillas del tablero con tiene_mina = True."""


class ColocacionAleatoria(EstrategiaColocacion):
    """Para jugar: minas en posiciones al azar (semilla opcional)."""

    def __init__(self, semilla: int | None = None) -> None:
        self.semilla = semilla

    def colocar(self, tablero: Tablero, minas: int) -> None:
        # TODO (Persona B)
        raise NotImplementedError


class ColocacionFija(EstrategiaColocacion):
    """Para pruebas: minas en posiciones (fila, columna) dadas."""

    def __init__(self, posiciones: list[tuple[int, int]]) -> None:
        self.posiciones = posiciones

    def colocar(self, tablero: Tablero, minas: int) -> None:
        # TODO (Persona B)
        raise NotImplementedError
