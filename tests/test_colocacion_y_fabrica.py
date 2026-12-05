import pytest

from buscaminas.modelo.colocacion import ColocacionAleatoria, ColocacionFija
from buscaminas.modelo.dificultad import Dificultad
from buscaminas.modelo.fabrica import FabricaJuego
from buscaminas.modelo.juego import EstadoJuego
from buscaminas.modelo.observable import Evento, Observable, Observador
from buscaminas.modelo.tablero import Tablero


class Registro(Observador):
    def __init__(self):
        self.recibidos = []

    def actualizar(self, evento, datos=None):
        self.recibidos.append((evento, datos))


class Anota(Observador):
    def __init__(self, nombre, lista):
        self.nombre = nombre
        self.lista = lista

    def actualizar(self, evento, datos=None):
        self.lista.append(self.nombre)


class Efimero(Observador):
    def __init__(self, observable):
        self.observable = observable
        self.veces = 0

    def actualizar(self, evento, datos=None):
        self.veces += 1
        self.observable.desuscribir(self)


def con_mina(tablero):
    return {
        (f, c)
        for f in range(tablero.filas)
        for c in range(tablero.columnas)
        if tablero.casilla(f, c).tiene_mina
    }


def test_aleatoria_cuenta_de_minas():
    tablero = Tablero(5, 5)
    ColocacionAleatoria().colocar(tablero, 7)
    assert tablero.contar_minas() == 7


def test_aleatoria_nunca_pone_mas_ni_menos_de_las_pedidas():
    for semilla in range(20):
        tablero = Tablero(4, 4)
        ColocacionAleatoria(semilla).colocar(tablero, 5)
        assert tablero.contar_minas() == 5


def test_aleatoria_misma_semilla_mismas_minas():
    a, b = Tablero(8, 8), Tablero(8, 8)
    ColocacionAleatoria(42).colocar(a, 10)
    ColocacionAleatoria(42).colocar(b, 10)
    assert con_mina(a) == con_mina(b)


def test_aleatoria_con_mas_minas_que_casillas():
    with pytest.raises(ValueError):
        ColocacionAleatoria().colocar(Tablero(2, 2), 5)


def test_fija_posiciones():
    tablero = Tablero(4, 4)
    ColocacionFija([(0, 0), (2, 3)]).colocar(tablero, 2)
    assert con_mina(tablero) == {(0, 0), (2, 3)}
    assert tablero.contar_minas() == 2


def test_fija_ignora_el_numero_de_minas():
    tablero = Tablero(4, 4)
    ColocacionFija([(0, 0)]).colocar(tablero, 5)
    assert tablero.contar_minas() == 1


def test_fija_posicion_fuera_del_tablero():
    with pytest.raises(IndexError):
        ColocacionFija([(4, 0)]).colocar(Tablero(4, 4), 1)


def test_las_estrategias_no_calculan_numeros():
    tablero = Tablero(3, 3)
    ColocacionFija([(1, 1)]).colocar(tablero, 1)
    assert tablero.casilla(0, 0).minas_vecinas == 0


def test_fabrica_niveles_clasicos():
    fabrica = FabricaJuego()
    assert fabrica.niveles() == ["Fácil", "Medio", "Difícil"]
    tamanos = {"Fácil": (9, 9), "Medio": (16, 16), "Difícil": (16, 30)}
    for nombre, (filas, columnas) in tamanos.items():
        juego = fabrica.crear(nombre, ColocacionFija([(0, 0)]))
        assert (juego.filas, juego.columnas) == (filas, columnas)


def test_fabrica_nivel_nuevo():
    fabrica = FabricaJuego()
    fabrica.registrar(Dificultad("Prueba", 3, 3, 2))
    assert "Prueba" in fabrica.niveles()
    juego = fabrica.crear("Prueba", ColocacionFija([(0, 0), (1, 1)]))
    assert (juego.filas, juego.columnas) == (3, 3)


def test_fabrica_sin_estrategia_coloca_las_minas_del_nivel():
    juego = FabricaJuego().crear("Fácil")
    assert juego.tablero.contar_minas() == 10


def test_fabrica_crea_juegos_independientes():
    fabrica = FabricaJuego()
    uno, otro = fabrica.crear("Fácil"), fabrica.crear("Fácil")
    assert uno is not otro
    assert uno.estado == EstadoJuego.EN_CURSO


def test_registrar_nombre_repetido():
    with pytest.raises(ValueError):
        FabricaJuego().registrar(Dificultad("Fácil", 5, 5, 3))


def test_registrar_con_demasiadas_minas():
    fabrica = FabricaJuego()
    with pytest.raises(ValueError):
        fabrica.registrar(Dificultad("Lleno", 2, 2, 4))
    with pytest.raises(ValueError):
        fabrica.registrar(Dificultad("Imposible", 2, 2, 5))


def test_crear_nombre_inexistente():
    with pytest.raises(KeyError):
        FabricaJuego().crear("No existe")


def test_observer_notifica():
    observable = Observable()
    a, b = Registro(), Registro()
    observable.suscribir(a)
    observable.suscribir(b)
    datos = {"fila": 1, "columna": 2}
    observable._notificar(Evento.CASILLA_CAMBIADA, datos)
    assert a.recibidos == [(Evento.CASILLA_CAMBIADA, datos)]
    assert b.recibidos == [(Evento.CASILLA_CAMBIADA, datos)]


def test_observer_notifica_en_orden_de_suscripcion():
    observable = Observable()
    orden = []
    observable.suscribir(Anota("primero", orden))
    observable.suscribir(Anota("segundo", orden))
    observable._notificar(Evento.PARTIDA_GANADA)
    assert orden == ["primero", "segundo"]


def test_suscribir_dos_veces_no_duplica():
    observable = Observable()
    registro = Registro()
    observable.suscribir(registro)
    observable.suscribir(registro)
    observable._notificar(Evento.PARTIDA_GANADA)
    assert len(registro.recibidos) == 1


def test_observador_desuscrito_deja_de_recibir():
    observable = Observable()
    registro = Registro()
    observable.suscribir(registro)
    observable.desuscribir(registro)
    observable._notificar(Evento.PARTIDA_GANADA)
    assert registro.recibidos == []


def test_desuscribir_sin_estar_suscrito_no_falla():
    Observable().desuscribir(Registro())


def test_observador_que_se_desuscribe_al_ser_notificado():
    observable = Observable()
    efimero = Efimero(observable)
    registro = Registro()
    observable.suscribir(efimero)
    observable.suscribir(registro)
    observable._notificar(Evento.PARTIDA_GANADA)
    observable._notificar(Evento.PARTIDA_GANADA)
    assert efimero.veces == 1
    assert len(registro.recibidos) == 2


def test_juego_notifica_al_perder():
    juego = FabricaJuego().crear("Fácil", ColocacionFija([(0, 0)]))
    registro = Registro()
    juego.suscribir(registro)
    juego.descubrir(0, 0)
    datos = {"fila": 0, "columna": 0}
    assert registro.recibidos == [
        (Evento.PARTIDA_INICIADA, None),
        (Evento.CASILLA_CAMBIADA, datos),
        (Evento.PARTIDA_PERDIDA, datos),
    ]
    assert juego.estado == EstadoJuego.PERDIDA


def test_juego_bandera_solo_emite_casilla_cambiada():
    juego = FabricaJuego().crear("Fácil", ColocacionFija([(0, 0)]))
    registro = Registro()
    juego.suscribir(registro)
    juego.alternar_bandera(1, 1)
    assert registro.recibidos == [(Evento.CASILLA_CAMBIADA, {"fila": 1, "columna": 1})]


def test_juego_notifica_cada_casilla_de_la_expansion():
    fabrica = FabricaJuego()
    fabrica.registrar(Dificultad("Fila", 1, 5, 1))
    juego = fabrica.crear("Fila", ColocacionFija([(0, 2)]))
    registro = Registro()
    juego.suscribir(registro)
    juego.descubrir(0, 0)
    assert registro.recibidos == [
        (Evento.PARTIDA_INICIADA, None),
        (Evento.CASILLA_CAMBIADA, {"fila": 0, "columna": 0}),
        (Evento.CASILLA_CAMBIADA, {"fila": 0, "columna": 1}),
    ]


def test_juego_notifica_la_victoria():
    fabrica = FabricaJuego()
    fabrica.registrar(Dificultad("Mini", 2, 2, 1))
    juego = fabrica.crear("Mini", ColocacionFija([(0, 0)]))
    registro = Registro()
    juego.suscribir(registro)
    for fila, columna in [(0, 1), (1, 0), (1, 1)]:
        juego.descubrir(fila, columna)
    assert registro.recibidos[-1] == (Evento.PARTIDA_GANADA, None)
    assert juego.estado == EstadoJuego.GANADA