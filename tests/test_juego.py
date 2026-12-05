from buscaminas.modelo.casilla import EstadoCasilla
from buscaminas.modelo.colocacion import EstrategiaColocacion
from buscaminas.modelo.dificultad import Dificultad
from buscaminas.modelo.juego import EstadoJuego, Juego
from buscaminas.modelo.observable import Evento


class MinasEn(EstrategiaColocacion):
    def __init__(self, posiciones):
        self.posiciones = posiciones

    def colocar(self, tablero, minas):
        for f, c in self.posiciones:
            tablero.casilla(f, c).tiene_mina = True


# guarda los eventos para no depender del Observer
class JuegoPrueba(Juego):
    def __init__(self, filas, columnas, minas):
        self.eventos = []
        dificultad = Dificultad("Prueba", filas, columnas, len(minas))
        super().__init__(dificultad, MinasEn(minas))

    def _notificar(self, evento, datos=None):
        self.eventos.append(evento)


def estado(juego, fila, columna):
    return juego.casilla(fila, columna).estado


def test_descubrir_mina_pierde():
    juego = JuegoPrueba(3, 3, [(1, 1)])
    juego.descubrir(1, 1)
    assert juego.estado == EstadoJuego.PERDIDA
    assert Evento.PARTIDA_PERDIDA in juego.eventos


def test_mina_en_la_primera_jugada_pierde():
    juego = JuegoPrueba(3, 3, [(0, 0)])
    juego.descubrir(0, 0)
    assert juego.estado == EstadoJuego.PERDIDA


def test_expansion_se_detiene_en_numeradas():
    juego = JuegoPrueba(1, 5, [(0, 2)])
    juego.descubrir(0, 0)
    assert estado(juego, 0, 0) == EstadoCasilla.DESCUBIERTA
    assert estado(juego, 0, 1) == EstadoCasilla.DESCUBIERTA
    assert estado(juego, 0, 3) == EstadoCasilla.CUBIERTA
    assert estado(juego, 0, 4) == EstadoCasilla.CUBIERTA
    assert juego.estado == EstadoJuego.EN_CURSO


def test_expansion_cubre_toda_la_zona_vacia():
    juego = JuegoPrueba(4, 4, [(0, 0)])
    juego.descubrir(3, 3)
    assert estado(juego, 0, 0) == EstadoCasilla.CUBIERTA
    assert estado(juego, 0, 1) == EstadoCasilla.DESCUBIERTA
    assert estado(juego, 3, 0) == EstadoCasilla.DESCUBIERTA
    assert juego.estado == EstadoJuego.GANADA


def test_expansion_no_pasa_por_banderas():
    juego = JuegoPrueba(1, 5, [(0, 2)])
    juego.alternar_bandera(0, 1)
    juego.descubrir(0, 0)
    assert estado(juego, 0, 0) == EstadoCasilla.DESCUBIERTA
    assert estado(juego, 0, 1) == EstadoCasilla.CON_BANDERA


def test_poner_y_quitar_bandera():
    juego = JuegoPrueba(3, 3, [(0, 0)])
    juego.alternar_bandera(1, 1)
    assert estado(juego, 1, 1) == EstadoCasilla.CON_BANDERA
    assert juego.banderas_colocadas == 1
    juego.alternar_bandera(1, 1)
    assert estado(juego, 1, 1) == EstadoCasilla.CUBIERTA
    assert juego.banderas_colocadas == 0


def test_no_se_descubre_con_bandera():
    juego = JuegoPrueba(3, 3, [(0, 0)])
    juego.alternar_bandera(0, 0)
    juego.descubrir(0, 0)
    assert juego.estado == EstadoJuego.EN_CURSO
    assert estado(juego, 0, 0) == EstadoCasilla.CON_BANDERA


def test_bandera_en_casilla_descubierta_se_ignora():
    juego = JuegoPrueba(2, 2, [(0, 0)])
    juego.descubrir(1, 1)
    juego.alternar_bandera(1, 1)
    assert estado(juego, 1, 1) == EstadoCasilla.DESCUBIERTA
    assert juego.banderas_colocadas == 0


def test_descubrir_dos_veces_no_repite_el_cambio():
    juego = JuegoPrueba(2, 2, [(0, 0)])
    juego.descubrir(1, 1)
    juego.descubrir(1, 1)
    assert juego.eventos.count(Evento.CASILLA_CAMBIADA) == 1


def test_victoria():
    juego = JuegoPrueba(2, 2, [(0, 0)])
    juego.descubrir(0, 1)
    juego.descubrir(1, 0)
    assert juego.estado == EstadoJuego.EN_CURSO
    juego.descubrir(1, 1)
    assert juego.estado == EstadoJuego.GANADA
    assert Evento.PARTIDA_GANADA in juego.eventos


def test_se_gana_sin_marcar_las_minas():
    juego = JuegoPrueba(2, 2, [(0, 0)])
    juego.alternar_bandera(0, 1)
    juego.alternar_bandera(0, 1)
    juego.descubrir(0, 1)
    juego.descubrir(1, 0)
    juego.descubrir(1, 1)
    assert juego.estado == EstadoJuego.GANADA


def test_partida_terminada_ignora_jugadas():
    juego = JuegoPrueba(3, 3, [(0, 0)])
    juego.descubrir(0, 0)
    juego.descubrir(2, 2)
    juego.alternar_bandera(1, 1)
    assert estado(juego, 2, 2) == EstadoCasilla.CUBIERTA
    assert estado(juego, 1, 1) == EstadoCasilla.CUBIERTA
    assert juego.banderas_colocadas == 0


def test_partida_iniciada_se_notifica_una_vez():
    juego = JuegoPrueba(2, 2, [(0, 0)])
    juego.descubrir(0, 1)
    juego.descubrir(1, 0)
    assert juego.eventos.count(Evento.PARTIDA_INICIADA) == 1
    assert juego.eventos[0] == Evento.PARTIDA_INICIADA


def test_poner_bandera_no_inicia_la_partida():
    juego = JuegoPrueba(2, 2, [(0, 0)])
    juego.alternar_bandera(0, 0)
    assert Evento.PARTIDA_INICIADA not in juego.eventos
