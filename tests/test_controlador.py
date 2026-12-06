from buscaminas.controlador.controlador import Controlador
from buscaminas.modelo.casilla import EstadoCasilla
from buscaminas.modelo.colocacion import ColocacionFija
from buscaminas.modelo.dificultad import Dificultad
from buscaminas.modelo.observable import Evento, Observador


class RaizFalsa:
    def __init__(self):
        self.programados = []
        self.cancelados = []

    def after(self, ms, funcion):
        identificador = len(self.programados) + 1
        self.programados.append((identificador, ms, funcion))
        return identificador

    def after_cancel(self, identificador):
        self.cancelados.append(identificador)


class VistaFalsa(Observador):
    def __init__(self):
        self.raiz = RaizFalsa()
        self.tableros = []
        self.tiempos = []
        self.eventos = []

    def construir_tablero(self, filas, columnas):
        self.tableros.append((filas, columnas))

    def mostrar_tiempo(self, segundos):
        self.tiempos.append(segundos)

    def actualizar(self, evento, datos=None):
        self.eventos.append(evento)


# mina fija en (0, 0): (0, 1) y (1, 0) quedan numeradas y no expanden
def controlador_de_prueba():
    controlador = Controlador()
    controlador.vista = VistaFalsa()
    crear = controlador.fabrica.crear
    controlador.fabrica.crear = lambda nombre: crear(nombre, ColocacionFija([(0, 0)]))
    return controlador


def test_nueva_partida_crea_el_juego_del_tamano_del_nivel():
    controlador = controlador_de_prueba()
    controlador.nueva_partida("Difícil")
    assert (controlador.juego.filas, controlador.juego.columnas) == (16, 30)
    assert controlador.vista.tableros == [(16, 30)]


def test_nueva_partida_reinicia_los_segundos():
    controlador = controlador_de_prueba()
    controlador.segundos = 5
    controlador.nueva_partida("Fácil")
    assert controlador.segundos == 0
    assert controlador.vista.tiempos == [0]


def test_nueva_partida_suscribe_la_vista_y_el_controlador():
    controlador = controlador_de_prueba()
    controlador.nueva_partida("Fácil")
    controlador.juego.descubrir(0, 1)
    assert controlador.vista.eventos == [Evento.PARTIDA_INICIADA, Evento.CASILLA_CAMBIADA]
    assert len(controlador.vista.raiz.programados) == 1


def test_el_juego_anterior_ya_no_notifica():
    controlador = controlador_de_prueba()
    controlador.nueva_partida("Fácil")
    anterior = controlador.juego
    controlador.nueva_partida("Fácil")
    anterior.descubrir(0, 1)
    assert controlador.vista.eventos == []
    assert controlador.vista.raiz.programados == []


def test_clic_izquierdo_descubre_la_casilla():
    controlador = controlador_de_prueba()
    controlador.nueva_partida("Fácil")
    controlador.al_clic_izquierdo(0, 1)
    assert controlador.juego.casilla(0, 1).estado == EstadoCasilla.DESCUBIERTA


def test_clic_derecho_pone_la_bandera():
    controlador = controlador_de_prueba()
    controlador.nueva_partida("Fácil")
    controlador.al_clic_derecho(1, 1)
    assert controlador.juego.casilla(1, 1).estado == EstadoCasilla.CON_BANDERA
    assert controlador.juego.banderas_colocadas == 1


def test_poner_bandera_no_programa_el_temporizador():
    controlador = controlador_de_prueba()
    controlador.nueva_partida("Fácil")
    controlador.al_clic_derecho(1, 1)
    assert controlador.vista.raiz.programados == []


def test_el_primer_descubrir_programa_un_tick_y_el_segundo_no():
    controlador = controlador_de_prueba()
    controlador.nueva_partida("Fácil")
    controlador.al_clic_izquierdo(0, 1)
    programados = controlador.vista.raiz.programados
    assert len(programados) == 1
    assert programados[0][1] == 1000
    assert programados[0][2] == controlador._tick
    controlador.al_clic_izquierdo(1, 0)
    assert len(programados) == 1


def test_tick_suma_un_segundo_y_reprograma():
    controlador = controlador_de_prueba()
    controlador.nueva_partida("Fácil")
    controlador.al_clic_izquierdo(0, 1)
    controlador._tick()
    assert controlador.segundos == 1
    assert controlador.vista.tiempos == [0, 1]
    programados = controlador.vista.raiz.programados
    assert len(programados) == 2
    assert programados[1][1] == 1000


def test_al_perder_se_cancela_el_temporizador():
    controlador = controlador_de_prueba()
    controlador.nueva_partida("Fácil")
    controlador.al_clic_izquierdo(0, 0)
    raiz = controlador.vista.raiz
    assert raiz.cancelados == [raiz.programados[0][0]]


def test_al_ganar_se_cancela_el_temporizador():
    controlador = controlador_de_prueba()
    controlador.fabrica.registrar(Dificultad("Mini", 2, 2, 1))
    controlador.nueva_partida("Mini")
    for fila, columna in [(0, 1), (1, 0), (1, 1)]:
        controlador.al_clic_izquierdo(fila, columna)
    raiz = controlador.vista.raiz
    assert raiz.cancelados == [raiz.programados[0][0]]


def test_nueva_partida_cancela_el_temporizador_programado():
    controlador = controlador_de_prueba()
    controlador.nueva_partida("Fácil")
    controlador.al_clic_izquierdo(0, 1)
    controlador.nueva_partida("Fácil")
    raiz = controlador.vista.raiz
    assert raiz.cancelados == [raiz.programados[0][0]]