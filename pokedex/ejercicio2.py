"""Ejercicio 2. Catalogo: Dex."""


class EspecieAusente(Exception):
    """El numero no esta en la dex."""


class Dex:
    """Catalogo de especies. En este ejercicio puede usar un list."""

    def __init__(self):
        raise NotImplementedError

    def anotar(self, especie):
        """Si el numero ya estaba, reemplaza ese objeto."""
        raise NotImplementedError

    def ficha(self, numero):
        """Devuelve la Especie. Si no esta, lanza EspecieAusente."""
        raise NotImplementedError

    def todas(self):
        """Devuelve las especies en el orden de carga."""
        raise NotImplementedError

    def tamano(self):
        """Devuelve cuantas especies hay."""
        raise NotImplementedError


# TEORIA:
# (responder aca)
