from __future__ import annotations

import random
from abc import ABC, abstractmethod

from buscaminas.modelo.tablero import Tablero


class EstrategiaColocacion(ABC):
    # solo marca tiene_mina, los numeros los calcula Juego despues
    @abstractmethod
    def colocar(self, tablero: Tablero, minas: int) -> None:
        ...


class ColocacionAleatoria(EstrategiaColocacion):
    def __init__(self, semilla: int | None = None) -> None:
        self.semilla = semilla

    def colocar(self, tablero: Tablero, minas: int) -> None:
        posiciones = [
            (f, c) for f in range(tablero.filas) for c in range(tablero.columnas)
        ]
        if minas > len(posiciones):
            raise ValueError("hay mas minas que casillas")
        # generador propio para que la misma semilla de siempre el mismo tablero
        rng = random.Random(self.semilla)
        for f, c in rng.sample(posiciones, minas):
            tablero.casilla(f, c).tiene_mina = True


class ColocacionFija(EstrategiaColocacion):
    def __init__(self, posiciones: list[tuple[int, int]]) -> None:
        self.posiciones = posiciones

    # es para pruebas: mandan las posiciones dadas, no el numero de minas
    def colocar(self, tablero: Tablero, minas: int) -> None:
        for f, c in self.posiciones:
            tablero.casilla(f, c).tiene_mina = True
