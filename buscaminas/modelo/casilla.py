from __future__ import annotations

from enum import Enum


class EstadoCasilla(Enum):
    CUBIERTA = "cubierta"
    DESCUBIERTA = "descubierta"
    CON_BANDERA = "con_bandera"


class Casilla:
    def __init__(self) -> None:
        self.tiene_mina: bool = False
        self.minas_vecinas: int = 0
        self.estado: EstadoCasilla = EstadoCasilla.CUBIERTA
