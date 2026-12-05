from __future__ import annotations

from buscaminas.modelo.casilla import Casilla


class Tablero:
    def __init__(self, filas: int, columnas: int) -> None:
        self.filas = filas
        self.columnas = columnas
        self._casillas: list[list[Casilla]] = [
            [Casilla() for _ in range(columnas)] for _ in range(filas)
        ]

    def dentro(self, fila: int, columna: int) -> bool:
        return 0 <= fila < self.filas and 0 <= columna < self.columnas

    def casilla(self, fila: int, columna: int) -> Casilla:
        # sin esto un indice negativo regresaria la casilla del otro lado
        if not self.dentro(fila, columna):
            raise IndexError(f"({fila}, {columna}) fuera del tablero")
        return self._casillas[fila][columna]

    def vecinos(self, fila: int, columna: int) -> list[tuple[int, int]]:
        resultado = []
        for df in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if df == 0 and dc == 0:
                    continue
                if self.dentro(fila + df, columna + dc):
                    resultado.append((fila + df, columna + dc))
        return resultado

    def contar_minas(self) -> int:
        total = 0
        for fila in self._casillas:
            for casilla in fila:
                if casilla.tiene_mina:
                    total += 1
        return total

    def calcular_numeros(self) -> None:
        for f in range(self.filas):
            for c in range(self.columnas):
                cuenta = 0
                for vf, vc in self.vecinos(f, c):
                    if self._casillas[vf][vc].tiene_mina:
                        cuenta += 1
                self._casillas[f][c].minas_vecinas = cuenta
