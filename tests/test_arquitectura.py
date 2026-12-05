"""Verifica la separación MVC: el modelo no depende de la interfaz."""

import ast
from pathlib import Path

MODELO = Path(__file__).resolve().parent.parent / "buscaminas" / "modelo"
PROHIBIDOS = {"tkinter", "vista", "controlador"}


def _modulos_importados(ruta: Path):
    arbol = ast.parse(ruta.read_text(encoding="utf-8"))
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.Import):
            for alias in nodo.names:
                yield alias.name
        elif isinstance(nodo, ast.ImportFrom):
            yield nodo.module or ""


def test_modelo_no_depende_de_la_interfaz():
    for archivo in MODELO.glob("*.py"):
        for modulo in _modulos_importados(archivo):
            partes = set(modulo.split("."))
            assert not (partes & PROHIBIDOS), (
                f"{archivo.name} importa '{modulo}': el modelo no puede "
                "depender de la vista, el controlador ni tkinter"
            )
