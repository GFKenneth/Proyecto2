"""Patrón Observer: el modelo avisa cambios sin conocer a la vista.

Responsable: Persona B.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from enum import Enum, auto


class Evento(Enum):
    CASILLA_CAMBIADA = auto()   # datos: {"fila": int, "columna": int}
    PARTIDA_INICIADA = auto()   # primera jugada: aquí arranca el temporizador
    PARTIDA_GANADA = auto()
    PARTIDA_PERDIDA = auto()


class Observador(ABC):
    @abstractmethod
    def actualizar(self, evento: Evento, datos: dict | None = None) -> None:
        """Se llama cuando el modelo emite un evento."""


class Observable:
    def __init__(self) -> None:
        self._observadores: list[Observador] = []

    def suscribir(self, observador: Observador) -> None:
        # TODO (Persona B)
        raise NotImplementedError

    def desuscribir(self, observador: Observador) -> None:
        # TODO (Persona B)
        raise NotImplementedError

    def _notificar(self, evento: Evento, datos: dict | None = None) -> None:
        # TODO (Persona B)
        raise NotImplementedError
