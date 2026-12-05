"""Interfaz gráfica (Tkinter). Es un Observador del modelo.

Responsable: Persona C.
"""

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
        """Crea la cuadrícula de botones/canvas. Enlaza clic izquierdo y derecho."""
        # TODO (Persona C)
        raise NotImplementedError

    def actualizar(self, evento: Evento, datos: dict | None = None) -> None:
        """Reacciona a los eventos del modelo (Observer)."""
        # TODO (Persona C)
        raise NotImplementedError

    def mostrar_tiempo(self, segundos: int) -> None:
        # TODO (Persona C)
        raise NotImplementedError

    def mostrar_minas(self) -> None:
        """Al perder, revela dónde estaban todas las minas."""
        # TODO (Persona C)
        raise NotImplementedError
