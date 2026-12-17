"""Ejercicio 4. Lista simple y setlist."""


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

    def quitar_codigo(self, codigo):
        """Quita el primer valor con ese codigo. Devuelve True o False."""
        raise NotImplementedError

    def hallar(self, codigo):
        """Devuelve el valor o None."""
        raise NotImplementedError

    def __iter__(self):
        raise NotImplementedError


class Setlist:
    """Pistas en una ListaSimple. Se puede repetir una pista."""

    def __init__(self):
        raise NotImplementedError

    def anotar(self, pista):
        """Inserta la pista al final."""
        raise NotImplementedError

    def retirar(self, codigo):
        """Saca la primera aparicion. Si no esta, PistaNoEncontrada."""
        raise NotImplementedError

    def cuantas(self):
        raise NotImplementedError

    def __iter__(self):
        raise NotImplementedError


# TEORIA:
# (responder aca)
