"""Patrón Factory: crea juegos a partir del nombre de un nivel.

Agregar un nivel nuevo = registrar una Dificultad, sin modificar código existente.
Responsable: Persona B.
"""

from __future__ import annotations

from buscaminas.modelo.colocacion import EstrategiaColocacion
from buscaminas.modelo.dificultad import DIFICIL, FACIL, MEDIO, Dificultad
from buscaminas.modelo.juego import Juego


class FabricaJuego:
    def __init__(self) -> None:
        self._niveles: dict[str, Dificultad] = {}
        for nivel in (FACIL, MEDIO, DIFICIL):
            self.registrar(nivel)

    def registrar(self, dificultad: Dificultad) -> None:
        # TODO (Persona B): validar que minas < filas * columnas
        raise NotImplementedError

    def niveles(self) -> list[str]:
        # TODO (Persona B)
        raise NotImplementedError

    def crear(self, nombre: str, estrategia: EstrategiaColocacion | None = None) -> Juego:
        """Crea un Juego. Si no se da estrategia, usa ColocacionAleatoria."""
        # TODO (Persona B)
        raise NotImplementedError
