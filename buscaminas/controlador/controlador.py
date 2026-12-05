from __future__ import annotations

from buscaminas.modelo.fabrica import FabricaJuego


# el temporizador estará aquí porque el modelo no conoce a Tkinter
class Controlador:
    def __init__(self) -> None:
        self.fabrica = FabricaJuego()
        self.juego = None
        self.vista = None
        self.segundos = 0

    def iniciar(self) -> None:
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
        # cuenta los segundos con after(1000, ...) y solo corre si la partida sigue
        # TODO (Persona C)
        raise NotImplementedError
