"""Ejercicio 2. Catalogo: Fonoteca."""


class PistaNoEncontrada(Exception):
    """El codigo no esta en la fonoteca."""


class Fonoteca:
    """Catalogo de pistas. En este ejercicio puede usar un list."""

    def __init__(self):
        raise NotImplementedError

    def incorporar(self, pista):
        """Si el codigo ya estaba, reemplaza ese objeto."""
        raise NotImplementedError

    def traer(self, codigo):
        """Devuelve la Pista. Si no esta, lanza PistaNoEncontrada."""
        raise NotImplementedError

    def recorrido(self):
        """Devuelve las pistas en el orden de carga."""
        raise NotImplementedError

    def cuantas(self):
        """Devuelve cuantas pistas hay."""
        raise NotImplementedError


# TEORIA:
# (responder aca)
