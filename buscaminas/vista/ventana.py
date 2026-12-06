from __future__ import annotations

import sys
import tkinter as tk

from buscaminas.modelo.casilla import EstadoCasilla
from buscaminas.modelo.observable import Evento, Observador

COLORES_NUMEROS = {
    1: "blue", 2: "green", 3: "red", 4: "navy",
    5: "brown", 6: "turquoise", 7: "black", 8: "gray",
}


class VistaBuscaminas(Observador):
    def __init__(self, raiz: tk.Tk) -> None:
        self.raiz = raiz
        self.controlador = None  # lo asigna el controlador
        self._tablero = None
        self._labels: list[list[tk.Label]] = []
        self._mina_pisada = None
        raiz.title("Buscaminas")
        raiz.resizable(False, False)

    def conectar_controlador(self, controlador) -> None:
        self.controlador = controlador
        barra = tk.Frame(self.raiz)
        barra.pack(padx=5, pady=5)
        self._nivel = tk.StringVar()
        tk.OptionMenu(
            barra, self._nivel, *controlador.fabrica.niveles(),
            command=controlador.nueva_partida,
        ).pack(side="left")
        self._minas = tk.Label(barra, width=10)
        self._minas.pack(side="left")
        self._tiempo = tk.Label(barra, width=10)
        self._tiempo.pack(side="left")
        tk.Button(
            barra, text="Nueva partida",
            command=lambda: controlador.nueva_partida(self._nivel.get()),
        ).pack(side="left")
        self._zona = tk.Frame(self.raiz)
        self._zona.pack(padx=5)
        self._estado = tk.Label(self.raiz)
        self._estado.pack(pady=5)

    def construir_tablero(self, filas: int, columnas: int) -> None:
        if self._tablero is not None:
            self._tablero.destroy()
        self._tablero = tk.Frame(self._zona)
        self._tablero.pack()
        self._labels = []
        self._mina_pisada = None
        for fila in range(filas):
            renglon = []
            for columna in range(columnas):
                label = tk.Label(
                    self._tablero, width=2, height=1, relief="raised", bg="gray",
                    anchor="center", justify="center", font=("Arial", 10, "bold"),
                )
                label.grid(row=fila, column=columna)
                # f y c se capturan por valor para que cada label use los suyos
                label.bind("<Button-1>", lambda e, f=fila, c=columna: self.controlador.al_clic_izquierdo(f, c))
                label.bind("<Button-3>", lambda e, f=fila, c=columna: self.controlador.al_clic_derecho(f, c))
                if sys.platform == "darwin":
                    label.bind("<Button-2>", lambda e, f=fila, c=columna: self.controlador.al_clic_derecho(f, c))
                renglon.append(label)
            self._labels.append(renglon)
        self._nivel.set(self.controlador.juego.dificultad.nombre)
        self._estado.config(text="En curso")
        self.mostrar_tiempo(0)
        self._actualizar_contador()

    def actualizar(self, evento: Evento, datos: dict | None = None) -> None:
        if evento == Evento.CASILLA_CAMBIADA:
            self._dibujar(datos["fila"], datos["columna"])
            self._actualizar_contador()
        elif evento == Evento.PARTIDA_GANADA:
            self._estado.config(text="Ganaste")
        elif evento == Evento.PARTIDA_PERDIDA:
            self._mina_pisada = (datos["fila"], datos["columna"])
            self._estado.config(text="Perdiste")
            self.mostrar_minas()

    def mostrar_tiempo(self, segundos: int) -> None:
        self._tiempo.config(text=f"Tiempo: {segundos}")

    def mostrar_minas(self) -> None:
        # Esto solo descubre la mina pisada, las demas se leen con tiene_mina
        juego = self.controlador.juego
        for fila in range(juego.filas):
            for columna in range(juego.columnas):
                casilla = juego.casilla(fila, columna)
                if casilla.tiene_mina and casilla.estado != EstadoCasilla.CON_BANDERA:
                    fondo = "red" if (fila, columna) == self._mina_pisada else "lightgray"
                    self._labels[fila][columna].config(text="*", fg="black", relief="sunken", bg=fondo)

    def _actualizar_contador(self) -> None:
        juego = self.controlador.juego
        self._minas.config(text=f"Minas: {juego.dificultad.minas - juego.banderas_colocadas}")

    def _dibujar(self, fila: int, columna: int) -> None:
        casilla = self.controlador.juego.casilla(fila, columna)
        label = self._labels[fila][columna]
        if casilla.estado == EstadoCasilla.CON_BANDERA:
            label.config(text="F", fg="red", relief="raised", bg="gray")
        elif casilla.estado == EstadoCasilla.DESCUBIERTA:
            numero = casilla.minas_vecinas
            label.config(
                text=str(numero) if numero > 0 else "",
                fg=COLORES_NUMEROS.get(numero, "black"),
                relief="sunken", bg="lightgray",
            )
        else:
            label.config(text="", relief="raised", bg="gray")