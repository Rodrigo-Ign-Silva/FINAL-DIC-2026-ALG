"""Ejercicio 5. Pila de escucha."""


class PilaSinElementos(Exception):
    """La pila no tiene elementos."""


class Pila:
    """Pila sobre ListaSimple."""

    def __init__(self):
        raise NotImplementedError

    def empujar(self, dato):
        raise NotImplementedError

    def sacar(self):
        """Si esta vacia, lanza PilaSinElementos."""
        raise NotImplementedError

    def mirar(self):
        """Si esta vacia, lanza PilaSinElementos."""
        raise NotImplementedError

    def sin_elementos(self):
        raise NotImplementedError


class PilaDeEscucha:
    """Pila de Pista."""

    def __init__(self):
        raise NotImplementedError

    def escuchar(self, pista):
        raise NotImplementedError

    def volver(self):
        """Devuelve la ultima pista y la saca. Vacia: PilaSinElementos."""
        raise NotImplementedError

    def actual(self):
        """Devuelve la ultima pista sin sacarla. Vacia: PilaSinElementos."""
        raise NotImplementedError


# TEORIA:
# (responder aca)
