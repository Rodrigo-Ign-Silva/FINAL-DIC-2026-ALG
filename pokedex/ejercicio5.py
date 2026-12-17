"""Ejercicio 5. Pila de acciones."""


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


class Bitacora:
    """Pila de acciones, cada una un string."""

    def __init__(self):
        raise NotImplementedError

    def registrar(self, accion):
        raise NotImplementedError

    def revertir(self):
        """Devuelve la ultima accion y la saca. Vacia: PilaSinElementos."""
        raise NotImplementedError

    def reciente(self):
        """Devuelve la ultima accion sin sacarla. Vacia: PilaSinElementos."""
        raise NotImplementedError


# TEORIA:
# (responder aca)
