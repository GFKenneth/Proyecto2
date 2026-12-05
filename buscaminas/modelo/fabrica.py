from __future__ import annotations

from buscaminas.modelo.colocacion import ColocacionAleatoria, EstrategiaColocacion
from buscaminas.modelo.dificultad import DIFICIL, FACIL, MEDIO, Dificultad
from buscaminas.modelo.juego import Juego


class FabricaJuego:
    def __init__(self) -> None:
        self._niveles: dict[str, Dificultad] = {}
        for nivel in (FACIL, MEDIO, DIFICIL):
            self.registrar(nivel)

    def registrar(self, dificultad: Dificultad) -> None:
        if dificultad.nombre in self._niveles:
            raise ValueError(f"el nivel {dificultad.nombre} ya existe")
        if dificultad.minas >= dificultad.filas * dificultad.columnas:
            raise ValueError("las minas deben ser menos que las casillas")
        self._niveles[dificultad.nombre] = dificultad

    def niveles(self) -> list[str]:
        return list(self._niveles)

    def crear(self, nombre: str, estrategia: EstrategiaColocacion | None = None) -> Juego:
        if nombre not in self._niveles:
            raise KeyError(nombre)
        if estrategia is None:
            estrategia = ColocacionAleatoria()
        return Juego(self._niveles[nombre], estrategia)
