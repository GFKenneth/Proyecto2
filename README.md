Proyecto 2: Buscaminas


Contenido del repositorio:
* buscaminas/: Paquete con el código del programa.
  * modelo/: Motor del juego MVC (tablero, reglas, patrones). 
  * vista/: Interfaz gráfica con Tkinter.
  * controlador/: Conecta la vista con el modelo y maneja el temporizador.
* tests/: Pruebas unitarias con pytest.
* docs/REPORTE_TECNICO.md: Reporte técnico sobre el proyecto.
* docs/REPORTE_LM.md: Reporte sobre el uso de modelos de lenguaje.
* main.py: Lugar para la entrada del programa.
* requirements.txt: Dependencias (solo pytest).


Requisitos para ejecutarlo:
* Python 3.10 o superior.
* Tkinter. Ya viene con Python en Windows y macOS (instalador de python.org). Para Debian o Ubuntu: `sudo apt install python3-tk`. En Arch: `sudo pacman -S tk`.
* pytest (solo para correr las pruebas).


Instrucciones de instalación y de ejecución:
Todos los comandos se ejecutan desde la carpeta raíz del proyecto (donde están `main.py` y la carpeta `buscaminas/`).
Instala las dependencias (solo se hace una vez):
pip install -r requirements.txt

Para ejecutar el juego:
python main.py


Cómo se juega:

* Elige el nivel en el selector de la parte superior: Fácil (9×9, 10 minas), Medio (16×16, 40) o Difícil (16×30, 99). El botón "Nueva partida" y cambiar de nivel reinician el juego.
* Clic izquierdo: descubre una casilla. Las casillas vacías descubren automáticamente su zona.
* Clic derecho: pone o quita una bandera.
* El tiempo empieza a correr con el primer clic izquierdo (poner una bandera no lo inicia) y se detiene al ganar o perder.
* Se gana al descubrir todas las casillas sin mina. Si se descubre una mina se pierde y se muestran todas las minas.

Pruebas

Para correr las pruebas:
python -m pytest
