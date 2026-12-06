from __future__ import annotations

from buscaminas.modelo.fabrica import FabricaJuego
from buscaminas.modelo.observable import Evento, Observador


# el temporizador estará aquí porque el modelo no conoce a Tkinter
class Controlador(Observador):
    def __init__(self) -> None:
        self.fabrica = FabricaJuego()
        self.juego = None
        self.vista = None
        self.segundos = 0
        self._after_id = None

    def iniciar(self) -> None:
        # tkinter y la vista se importan en esta parte para que las pruebas corran sin Tk
        import tkinter as tk

        from buscaminas.vista.ventana import VistaBuscaminas

        raiz = tk.Tk()
        self.vista = VistaBuscaminas(raiz)
        self.vista.conectar_controlador(self)
        self.nueva_partida(self.fabrica.niveles()[0])
        raiz.mainloop()

    def nueva_partida(self, nivel: str) -> None:
        self._detener_tiempo()
        if self.juego is not None:
            self.juego.desuscribir(self.vista)
            self.juego.desuscribir(self)
        self.juego = self.fabrica.crear(nivel)
        self.segundos = 0
        self.vista.construir_tablero(self.juego.filas, self.juego.columnas)
        self.vista.mostrar_tiempo(0)
        self.juego.suscribir(self.vista)
        self.juego.suscribir(self)

    def al_clic_izquierdo(self, fila: int, columna: int) -> None:
        self.juego.descubrir(fila, columna)

    def al_clic_derecho(self, fila: int, columna: int) -> None:
        self.juego.alternar_bandera(fila, columna)

    def actualizar(self, evento: Evento, datos: dict | None = None) -> None:
        if evento == Evento.PARTIDA_INICIADA:
            self._after_id = self.vista.raiz.after(1000, self._tick)
        elif evento in (Evento.PARTIDA_GANADA, Evento.PARTIDA_PERDIDA):
            self._detener_tiempo()

    def _detener_tiempo(self) -> None:
        if self._after_id is not None:
            self.vista.raiz.after_cancel(self._after_id)
            self._after_id = None

    # cuenta los segundos con after(1000, ...) y solo corre si la partida sigue
    def _tick(self) -> None:
        self.segundos += 1
        self.vista.mostrar_tiempo(self.segundos)
        self._after_id = self.vista.raiz.after(1000, self._tick)