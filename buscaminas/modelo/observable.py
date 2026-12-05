from __future__ import annotations

from abc import ABC, abstractmethod
from enum import Enum, auto


class Evento(Enum):
    CASILLA_CAMBIADA = auto()  # datos: {"fila": f, "columna": c}
    PARTIDA_INICIADA = auto()  # primera casilla descubierta, arranca el temporizador
    PARTIDA_GANADA = auto()
    PARTIDA_PERDIDA = auto()   # datos: {"fila": f, "columna": c} de la mina pisada


class Observador(ABC):
    @abstractmethod
    def actualizar(self, evento: Evento, datos: dict | None = None) -> None:
        ...


class Observable:
    def __init__(self) -> None:
        self._observadores: list[Observador] = []

    def suscribir(self, observador: Observador) -> None:
        if observador not in self._observadores:
            self._observadores.append(observador)

    def desuscribir(self, observador: Observador) -> None:
        if observador in self._observadores:
            self._observadores.remove(observador)

    def _notificar(self, evento: Evento, datos: dict | None = None) -> None:
        # se itera una copia por si un observador se desuscribe al ser notificado
        for observador in list(self._observadores):
            observador.actualizar(evento, datos)
