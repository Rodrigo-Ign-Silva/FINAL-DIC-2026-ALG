"""Ejercicio 10. Archivo binario de pistas."""

import struct


def guardar_binario(ruta, fonoteca):
    """Encabezado '<4sHIH' y registros '<H24s32s12sII'. Magia b'DISC'."""
    raise NotImplementedError


def cargar_binario(ruta):
    """Devuelve una Fonoteca. disco queda vacio. Magia invalida: ArchivoMalFormado."""
    raise NotImplementedError


def actualizar_segundos(ruta, posicion, segundos):
    """Escribe solo el campo segundos del registro. Posicion desde 0."""
    raise NotImplementedError


# TEORIA:
# (responder aca)
