"""Ejercicio 10. Archivo binario de especies."""

import struct


def guardar_binario(ruta, dex):
    """Encabezado '<4sHIH' y registros '<H16s10s10sHHH'. Magia b'PKDX'."""
    raise NotImplementedError


def cargar_binario(ruta):
    """Devuelve una Dex. resistencia 0 y region 3. Magia invalida: ArchivoMalFormado."""
    raise NotImplementedError


def actualizar_fuerza(ruta, posicion, fuerza):
    """Escribe solo el campo fuerza del registro. Posicion desde 0."""
    raise NotImplementedError


# TEORIA:
# (responder aca)
