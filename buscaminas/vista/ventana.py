from __future__ import annotations

import tkinter as tk

from buscaminas.modelo.observable import Evento, Observador


class VistaBuscaminas(Observador):
    def __init__(self, raiz: tk.Tk) -> None:
        self.raiz = raiz
        self.controlador = None  # lo asigna el controlador

    def conectar_controlador(self, controlador) -> None:
        self.controlador = controlador

    def construir_tablero(self, filas: int, columnas: int) -> None:
        # TODO (Persona C)
        raise NotImplementedError

    def actualizar(self, evento: Evento, datos: dict | None = None) -> None:
        # TODO (Persona C)
        raise NotImplementedError

    def mostrar_tiempo(self, segundos: int) -> None:
        # TODO (Persona C)
        raise NotImplementedError

    def mostrar_minas(self) -> None:
        # Esto solo descubre la mina pisada, las demas se leen con tiene_mina
        # TODO (Persona C)
        raise NotImplementedError
