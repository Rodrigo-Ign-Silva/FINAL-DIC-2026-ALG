"""Ejercicio 2. Catalogo: Cuaderno."""


class RecetaAusente(Exception):
    """El codigo no esta en el cuaderno."""


class Cuaderno:
    """Catalogo de platos. En este ejercicio puede usar un list."""

    def __init__(self):
        raise NotImplementedError

    def anotar(self, plato):
        """Si el codigo ya estaba, reemplaza ese objeto."""
        raise NotImplementedError

    def abrir(self, codigo):
        """Devuelve el Plato. Si no esta, lanza RecetaAusente."""
        raise NotImplementedError

    def hojas(self):
        """Devuelve los platos en el orden de carga."""
        raise NotImplementedError

    def cuantos(self):
        """Devuelve cuantos platos hay."""
        raise NotImplementedError


# TEORIA:
# (responder aca)
