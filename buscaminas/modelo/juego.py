from __future__ import annotations

from collections import deque
from enum import Enum

from buscaminas.modelo.casilla import Casilla, EstadoCasilla
from buscaminas.modelo.colocacion import EstrategiaColocacion
from buscaminas.modelo.dificultad import Dificultad
from buscaminas.modelo.observable import Evento, Observable
from buscaminas.modelo.tablero import Tablero


class EstadoJuego(Enum):
    EN_CURSO = "en_curso"
    GANADA = "ganada"
    PERDIDA = "perdida"


class Juego(Observable):
    def __init__(self, dificultad: Dificultad, estrategia: EstrategiaColocacion) -> None:
        super().__init__()
        self.dificultad = dificultad
        self.tablero = Tablero(dificultad.filas, dificultad.columnas)
        self.estado = EstadoJuego.EN_CURSO
        self._primera_jugada_hecha = False
        self._banderas = 0
        estrategia.colocar(self.tablero, dificultad.minas)
        self.tablero.calcular_numeros()
        # se gana al descubrir todas las casillas sin mina
        total = dificultad.filas * dificultad.columnas
        self._por_descubrir = total - self.tablero.contar_minas()

    @property
    def filas(self) -> int:
        return self.tablero.filas

    @property
    def columnas(self) -> int:
        return self.tablero.columnas

    @property
    def banderas_colocadas(self) -> int:
        return self._banderas

    def casilla(self, fila: int, columna: int) -> Casilla:
        return self.tablero.casilla(fila, columna)

    def descubrir(self, fila: int, columna: int) -> None:
        if self.estado != EstadoJuego.EN_CURSO:
            return
        casilla = self.tablero.casilla(fila, columna)
        # ya descubierta o con bandera: no se hace nada
        if casilla.estado != EstadoCasilla.CUBIERTA:
            return
        if not self._primera_jugada_hecha:
            self._primera_jugada_hecha = True
            self._notificar(Evento.PARTIDA_INICIADA)
        if casilla.tiene_mina:
            self._perder(fila, columna)
            return
        self._expandir(fila, columna)
        if self._por_descubrir == 0:
            self.estado = EstadoJuego.GANADA
            self._notificar(Evento.PARTIDA_GANADA)

    def alternar_bandera(self, fila: int, columna: int) -> None:
        if self.estado != EstadoJuego.EN_CURSO:
            return
        casilla = self.tablero.casilla(fila, columna)
        if casilla.estado == EstadoCasilla.CUBIERTA:
            casilla.estado = EstadoCasilla.CON_BANDERA
            self._banderas += 1
        elif casilla.estado == EstadoCasilla.CON_BANDERA:
            casilla.estado = EstadoCasilla.CUBIERTA
            self._banderas -= 1
        else:
            return
        self._notificar(Evento.CASILLA_CAMBIADA, {"fila": fila, "columna": columna})

    def _perder(self, fila: int, columna: int) -> None:
        self.tablero.casilla(fila, columna).estado = EstadoCasilla.DESCUBIERTA
        self.estado = EstadoJuego.PERDIDA
        datos = {"fila": fila, "columna": columna}
        self._notificar(Evento.CASILLA_CAMBIADA, datos)
        self._notificar(Evento.PARTIDA_PERDIDA, datos)

    def _expandir(self, fila: int, columna: int) -> None:
        queue = deque([(fila, columna)])
        while queue:
            f, c = queue.popleft()
            casilla = self.tablero.casilla(f, c)
            # una casilla puede entrar varias veces a la cola
            if casilla.estado != EstadoCasilla.CUBIERTA:
                continue
            casilla.estado = EstadoCasilla.DESCUBIERTA
            self._por_descubrir -= 1
            self._notificar(Evento.CASILLA_CAMBIADA, {"fila": f, "columna": c})
            # solo las casillas vacias propagan
            if casilla.minas_vecinas == 0:
                for vecino in self.tablero.vecinos(f, c):
                    queue.append(vecino)
