"""Controlador: traduce eventos de la vista en llamadas al modelo.

También maneja el temporizador (el modelo no conoce a Tkinter).
Responsable: Persona C.
"""

from __future__ import annotations

from buscaminas.modelo.fabrica import FabricaJuego


class Controlador:
    def __init__(self) -> None:
        self.fabrica = FabricaJuego()
        self.juego = None
        self.vista = None
        self.segundos = 0

    def iniciar(self) -> None:
        """Crea la ventana, la primera partida y arranca el mainloop."""
        # TODO (Persona C)
        raise NotImplementedError

    def nueva_partida(self, nivel: str) -> None:
        # TODO (Persona C)
        raise NotImplementedError

    def al_clic_izquierdo(self, fila: int, columna: int) -> None:
        # TODO (Persona C)
        raise NotImplementedError

    def al_clic_derecho(self, fila: int, columna: int) -> None:
        # TODO (Persona C)
        raise NotImplementedError

    def _tick(self) -> None:
        """Cuenta segundos con root.after(1000, ...). Solo corre si la partida sigue."""
        # TODO (Persona C)
        raise NotImplementedError
