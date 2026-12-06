# Definición del problema

Como entrada, el programa recibe las acciones del jugador mediante una interfaz gráfica: elegir un nivel de dificultad (Fácil 9×9 con 10 minas, Medio 16×16 con 40 o Difícil 16×30 con 99), hacer clic izquierdo sobre una casilla para descubrirla y hacer clic derecho para poner o quitar una bandera.
Como salida, muestra en pantalla el estado actual de la partida: el tablero con cada casilla cubierta, con bandera o descubierta (con el número de minas vecinas), las minas restantes (minas del nivel menos banderas colocadas), un temporizador en segundos y el resultado de la partida, el cual es partida ganada si se descubren todas las casillas sin mina, o perdida si se descubre una mina, caso en el que se revelan todas las minas del tablero.
Las minas se distribuyen al azar al iniciar cada partida. Al ganar o perder, el tablero deja de responder a clics hasta que el jugador inicia una nueva partida, del mismo nivel o de otro. Además, al descubrir una casilla sin minas vecinas el juego descubre automáticamente la zona vacía a su alrededor (expansión automática), y el temporizador comienza con la primera jugada.



# Arsenal

Usamos **Python 3.10 o superior**, **Tkinter** para la interfaz gráfica y **pytest** para las pruebas. Todo es biblioteca estándar a excepción de pytest.

**Python**
Decidimos este lenguaje dado que permite expresar los patrones de diseño con poco código. El Strategy y el Observer son clases abstractas (`ABC`) con un solo método, y el Factory es un catálogo de niveles listos para usarse, sin configuraciones extra. `Enum` y `dataclass` modelan directamente los datos del juego: los estados de una casilla, los eventos y la dificultad (que se deja fija para que nadie pueda cambiarla por error). Así los valores válidos quedan en el código y no en cadenas sueltas.

**Tkinter**
Viene con Python, por lo que corre el juego sin instalar nada extra. Cubre la exigencia de la interfaz en cuanto a responder a eventos del ratón. Separamos lo que el jugador ve en pantalla de las reglas internas del juego (y una prueba (`test_arquitectura.py`) asegura su funcionalidad). De esta forma se puede cambiar el diseño fácilmente al no tener que tocar algo de la lógica del juego.

**pytest**
Lo usamos para tener muchas pruebas pequeñas para cada lógica del juego. Las pruebas son funciones con `assert`, sin clases ni métodos especiales. Sus mensajes de fallo señalan qué valor no coincide si existe algún error en el código.



# Análisis del problema

Los supuestos que hicimos fueron los siguientes (además de los esperados de un juego de Buscaminas):
La primer jugada no es segura, por lo que podrías perder en la primer jugada (ya establecido en el proyecto).
Consideramos que poner una bandera no cuenta como primer jugada, así que el tiempo no inicia hasta que se descubra una casilla
Al perder, el modelo solo descubre lo que hay en la mina pisada. Pues mostrar las demás ya es parte de la vista, pues no tiene caso que el modelo tenga lógica en cuanto a su presentación.
Las minas restantes las calculamos como las minas del nivel menos las banderas colocadas, por lo que podrían salir "negativas" si se ponen más banderas que minas.



# Casos límite que identificamos y probamos:
Las orillas y esquinas, pues una casilla puede tener 8, 5 o 3 vecinos. Un índice negativo en Python devolvería la casilla del otro lado del tablero, así que `Tablero.casilla` lanza `IndexError` fuera de rango.

La expansión automática del juego, esta se detiene en las casillas con número, no pasa por casillas con bandera y cubre toda la zona vacía conectada. Es iterativa mediante una cola.

Jugadas que no hacen nada como descubrir una casilla ya descubierta o con bandera, poner una bandera sobre una casilla descubierta y cualquier jugada después de que la partida terminó.

Victoria sin marcar las minas, ya que las banderas no afectan el resultado.

El temporizador `PARTIDA_INICIADA` se emite una sola vez, y al reiniciar a media partida se cancela el reloj anterior y se retira el juego anterior, para no tener dos relojes ni avisos de una partida vieja.

La fábrica rechaza un nivel repetido o con tantas minas como casillas o más (`ValueError`), y un nivel inexistente (`KeyError`). La colocación aleatoria rechaza más minas que casillas.

**Requisitos funcionales:** Tener los niveles Fácil, Medio y Difícil; descubrir las casillas (que haya expansión automática); poner y quitar banderas; detectar victoria y derrota, mostrar todas las minas al perder; mostrar minas restantes y un temporizador que inicia con la primera jugada; permitir iniciar una partida nueva del mismo nivel o de otro.

**Requisitos no funcionales:** que el modelo no dependa de la interfaz (verificado con una prueba); que agregar un nivel o una forma de colocar minas no requiera modificar código existente; que el motor sea posible de funcionar sin abrir ventanas; que se mantenga un código robusto y limpio.



# Patrones de diseño

Usamos tres patrones: Strategy, Factory y Observer.

**Strategy: colocación de minas**
Problema: las minas deben ser aleatorias al jugar, pero predecibles en las pruebas para verificar cada regla.
Para eso hicimos `EstrategiaColocacion` (`colocacion.py`) que define el método colocar. `ColocacionAleatoria` se usa en el juego real (con semilla opcional) y `ColocacionFija` en las pruebas. Juego la recibe en su constructor sin conocer su implementación.
Una alternativa que descartamos fue usar un if o random dentro de `Juego`, lo que mezclaría la colocación con las reglas y haría que las pruebas dependieran del azar. Con Strategy, añadir otra forma de colocación requiere solo una clase nueva, sin tocar `Juego`.

**Factory: creación de partidas por nivel**
Problema: cada nivel combina filas, columnas y minas, y requiere construir el `Juego` correspondiente con su estrategia.
Mediante `FabricaJuego` (`fabrica.py`) se almacenan las dificultades en un diccionario por nombre. `registrar` añade un nivel validando que tenga menos minas que casillas, y `crear(nombre, estrategia)` devuelve un `Juego` nuevo (aleatorio por defecto).
Con la fábrica, agregar un nivel solo requiere llamar a `registrar(Dificultad(...))`.

**Observer: actualización de la vista y del temporizador**
Problema: la interfaz debe reflejar los cambios del modelo (casillas, victoria, derrota) sin que este dependa de ella.
Usamos Observer para esto, `Juego` hereda de `Observable` y emite eventos (`CASILLA_CAMBIADA`, `PARTIDA_INICIADA`, `PARTIDA_GANADA`, `PARTIDA_PERDIDA`). La vista y el controlador implementan `Observador`: la vista redibuja solo la casilla modificada y el controlador gestiona el temporizador. El modelo solo conoce la interfaz Observador.
Una alternativa eran las llamadas directas del modelo a la vista pero esto para nada cumpliría con las consideraciones de la MVC.



# Diagrama de clases

Adjuntado como archivo (Diagrama_Clases.png).