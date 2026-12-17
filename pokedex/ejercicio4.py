"""Ejercicio 4. Lista simple y plantel."""


class PlantelCompleto(Exception):
    """El plantel ya tiene 4 especies."""


class Nodo:
    """Nodo de lista simple: valor y proximo."""

    def __init__(self, valor):
        raise NotImplementedError


class ListaSimple:
    """Lista enlazada simple. No usar list de Python por debajo."""

    def __init__(self):
        raise NotImplementedError

    def vacia(self):
        raise NotImplementedError

    def largo(self):
        raise NotImplementedError

    def poner_al_final(self, valor):
        raise NotImplementedError

    def poner_al_inicio(self, valor):
        raise NotImplementedError

    def sacar_cabeza(self):
        """Saca el primer nodo y devuelve su valor."""
        raise NotImplementedError

    def quitar_codigo(self, numero):
        """Quita el primer valor con ese numero. Devuelve True o False."""
        raise NotImplementedError

    def hallar(self, numero):
        """Devuelve el valor o None."""
        raise NotImplementedError

    def __iter__(self):
        raise NotImplementedError


class Plantel:
    """Especies en una ListaSimple. Maximo 4."""

    def __init__(self):
        raise NotImplementedError

    def sumar(self, especie):
        """Inserta al final. El quinto intento lanza PlantelCompleto."""
        raise NotImplementedError

    def sacar(self, numero):
        """Si el numero no esta, lanza EspecieAusente."""
        raise NotImplementedError

    def ocupados(self):
        raise NotImplementedError

    def __iter__(self):
        raise NotImplementedError


# TEORIA:
# (responder aca)
