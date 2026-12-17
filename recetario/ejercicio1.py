"""Ejercicio 1. Entidad del catalogo: Plato."""


class Plato:
    """Plato del cuaderno.

    Constructor, en este orden: codigo, nombre, minutos, nivel, tipo.
    """

    def __init__(self, codigo, nombre, minutos, nivel, tipo):
        raise NotImplementedError

    def __str__(self):
        """Formato: '22 Enchiladas verdes | 55 min | media | plato'."""
        raise NotImplementedError

    def __eq__(self, otro):
        """Verdadero si otro es un Plato con el mismo codigo."""
        raise NotImplementedError


# TEORIA:
# (responder aca)
