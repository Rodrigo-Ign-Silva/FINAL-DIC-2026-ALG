"""Ejercicio 4. Lista simple y plan semanal."""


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

    def quitar_si(self, condicion):
        """Quita el primer valor que cumple condicion. Devuelve True o False."""
        raise NotImplementedError

    def __iter__(self):
        raise NotImplementedError


class PlanSemanal:
    """Pares (comida, plato) en una ListaSimple.

    Comidas validas: desayuno, almuerzo, merienda, cena.
    """

    def __init__(self):
        raise NotImplementedError

    def asignar(self, comida, plato):
        """Reemplaza en el lugar si la comida ya estaba. Nombre invalido: ValueError."""
        raise NotImplementedError

    def liberar(self, comida):
        """Si la comida no tiene plato, lanza RecetaAusente."""
        raise NotImplementedError

    def plato_de(self, comida):
        """Si la comida no tiene plato, lanza RecetaAusente."""
        raise NotImplementedError

    def __iter__(self):
        raise NotImplementedError


# TEORIA:
# (responder aca)
