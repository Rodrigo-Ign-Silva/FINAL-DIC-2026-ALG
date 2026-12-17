"""Ejercicio 5. Pila de cocina."""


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


class BitacoraCocina:
    """Pila de Plato."""

    def __init__(self):
        raise NotImplementedError

    def preparar(self, plato):
        raise NotImplementedError

    def retroceder(self):
        """Devuelve el ultimo plato y lo saca. Vacia: PilaSinElementos."""
        raise NotImplementedError

    def vigente(self):
        """Devuelve el ultimo plato sin sacarlo. Vacia: PilaSinElementos."""
        raise NotImplementedError


# TEORIA:
# (responder aca)
