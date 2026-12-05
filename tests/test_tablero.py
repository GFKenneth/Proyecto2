import pytest

from buscaminas.modelo.tablero import Tablero


def test_dentro():
    tablero = Tablero(4, 5)
    assert tablero.dentro(0, 0)
    assert tablero.dentro(3, 4)
    assert not tablero.dentro(-1, 0)
    assert not tablero.dentro(0, 5)
    assert not tablero.dentro(4, 0)


def test_casilla_fuera_del_tablero():
    tablero = Tablero(3, 3)
    with pytest.raises(IndexError):
        tablero.casilla(-1, 0)
    with pytest.raises(IndexError):
        tablero.casilla(0, 3)


def test_vecinos_interior():
    assert len(Tablero(5, 5).vecinos(2, 2)) == 8


def test_vecinos_orilla():
    tablero = Tablero(5, 5)
    assert len(tablero.vecinos(0, 2)) == 5
    assert len(tablero.vecinos(2, 4)) == 5


def test_vecinos_esquina():
    tablero = Tablero(5, 5)
    assert len(tablero.vecinos(0, 0)) == 3
    assert len(tablero.vecinos(4, 4)) == 3


def test_vecinos_no_incluye_la_propia_casilla():
    assert (2, 2) not in Tablero(5, 5).vecinos(2, 2)


def test_contar_minas():
    tablero = Tablero(3, 3)
    tablero.casilla(0, 0).tiene_mina = True
    tablero.casilla(2, 1).tiene_mina = True
    assert tablero.contar_minas() == 2


def test_calcular_numeros():
    tablero = Tablero(3, 3)
    tablero.casilla(0, 0).tiene_mina = True
    tablero.casilla(0, 2).tiene_mina = True
    tablero.calcular_numeros()
    assert tablero.casilla(0, 1).minas_vecinas == 2
    assert tablero.casilla(1, 1).minas_vecinas == 2
    assert tablero.casilla(1, 0).minas_vecinas == 1
    assert tablero.casilla(2, 2).minas_vecinas == 0
