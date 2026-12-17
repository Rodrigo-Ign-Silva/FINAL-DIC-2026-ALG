"""Ejercicio 1. Entidad del catalogo: Especie."""


class Especie:
    """Especie de la dex.

    Constructor, en este orden: numero, nombre, primario, secundario,
    vitalidad, fuerza, resistencia, rapidez, region.
    secundario puede ser "".
    """

    def __init__(self, numero, nombre, primario, secundario, vitalidad, fuerza, resistencia, rapidez, region):
        raise NotImplementedError

    def __str__(self):
        """Con secundario: '280 Ralts [Psiquico/Hada]'. Sin secundario: '252 Treecko [Planta]'."""
        raise NotImplementedError

    def __eq__(self, otro):
        """Verdadero si otro es una Especie con el mismo numero."""
        raise NotImplementedError


# TEORIA:
# (responder aca)
