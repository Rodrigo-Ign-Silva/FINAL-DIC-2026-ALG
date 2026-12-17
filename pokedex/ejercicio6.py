"""Ejercicio 6. Turnera."""


class ColaSinElementos(Exception):
    """La cola no tiene elementos."""


class Cola:
    """Cola sobre ListaSimple."""

    def __init__(self):
        raise NotImplementedError

    def entrar(self, dato):
        raise NotImplementedError

    def salir(self):
        """Si esta vacia, lanza ColaSinElementos."""
        raise NotImplementedError

    def ver_primero(self):
        """Si esta vacia, lanza ColaSinElementos."""
        raise NotImplementedError

    def sin_elementos(self):
        raise NotImplementedError


class Turnera:
    """Cola de Especie."""

    def __init__(self):
        raise NotImplementedError

    def formar(self, especie):
        raise NotImplementedError

    def atender(self):
        """Devuelve la que espera hace mas tiempo y la saca. Vacia: ColaSinElementos."""
        raise NotImplementedError

    def en_espera(self):
        """La muestra sin sacarla. Vacia: ColaSinElementos."""
        raise NotImplementedError


# TEORIA:
# (responder aca)
