"""Punto de entrada del Buscaminas."""

from buscaminas.controlador.controlador import Controlador


def main() -> None:
    Controlador().iniciar()


if __name__ == "__main__":
    main()
