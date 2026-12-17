"""Ejercicio 3. Relacion recursiva: componentes."""


class BaseAusente(Exception):
    """Una base no esta en el cuaderno."""


class InsumoVacio(Exception):
    """Una fila de insumos tiene el nombre vacio."""


def componentes(codigo, cuaderno, bases, insumos):
    """Insumos del plato y de sus bases.

    bases: lista de (plato_codigo, base_codigo).
    insumos: lista de (plato_codigo, nombre, cantidad, unidad).
    Primero cada base, en orden; despues los insumos propios.
    Devuelve lista de (nombre, cantidad, unidad).
    """
    raise NotImplementedError


# TEORIA:
# (responder aca)
