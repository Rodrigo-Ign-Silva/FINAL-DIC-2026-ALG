"""Ejercicio 6. Fila de pedidos."""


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


class FilaDePedidos:
    """Cola de Pista."""

    def __init__(self):
        raise NotImplementedError

    def pedir(self, pista):
        raise NotImplementedError

    def pasar(self):
        """Devuelve la primera pista y la saca. Vacia: ColaSinElementos."""
        raise NotImplementedError

    def en_puerta(self):
        """Muestra la primera sin sacarla. Vacia: ColaSinElementos."""
        raise NotImplementedError


# TEORIA:
# (responder aca)
