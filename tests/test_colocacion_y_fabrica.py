"""Pruebas de Strategy, Factory y Observer (Persona B)."""

import pytest


@pytest.mark.skip(reason="TODO: ColocacionAleatoria coloca exactamente N minas distintas")
def test_aleatoria_cuenta_de_minas():
    ...


@pytest.mark.skip(reason="TODO: ColocacionFija respeta las posiciones dadas")
def test_fija_posiciones():
    ...


@pytest.mark.skip(reason="TODO: la fábrica crea los tres niveles con tamaño y minas correctos")
def test_fabrica_niveles_clasicos():
    ...


@pytest.mark.skip(reason="TODO: registrar un nivel nuevo sin modificar la fábrica")
def test_fabrica_nivel_nuevo():
    ...


@pytest.mark.skip(reason="TODO: los observadores reciben los eventos del juego")
def test_observer_notifica():
    ...
