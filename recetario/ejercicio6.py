"""Ejercicio 6. Turnos de cocina."""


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


class TurnosCocina:
    """Cola de Plato."""

    def __init__(self):
        raise NotImplementedError

    def agendar(self, plato):
        raise NotImplementedError

    def despachar(self):
        """Devuelve el primero y lo saca. Vacia: ColaSinElementos."""
        raise NotImplementedError

    def en_frente(self):
        """Lo muestra sin sacarlo. Vacia: ColaSinElementos."""
        raise NotImplementedError


# TEORIA:
# (responder aca)
