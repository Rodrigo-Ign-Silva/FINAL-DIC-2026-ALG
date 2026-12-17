"""Ejercicio 9. CSV de platos e insumos."""

import csv


class ArchivoMalFormado(Exception):
    """El archivo no tiene el formato pedido."""


def exportar_platos(ruta, cuaderno):
    """Escribe nombre,codigo,tipo,nivel,minutos."""
    raise NotImplementedError


def importar_platos(ruta):
    """Devuelve un Cuaderno. Si el archivo no sirve, ArchivoMalFormado."""
    raise NotImplementedError


def exportar_insumos(ruta, insumos):
    """Escribe unidad,cantidad,nombre,codigo."""
    raise NotImplementedError


def importar_insumos(ruta):
    """Devuelve lista de (codigo, nombre, cantidad, unidad)."""
    raise NotImplementedError


# TEORIA:
# (responder aca)
