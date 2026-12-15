# estructuras/pila.py
"""Implementación desde cero de una Pila (LIFO) genérica usando nodos."""

from __future__ import annotations
from typing import Generic, Optional, TypeVar

from estructuras.nodo import Nodo

T = TypeVar("T")


class Pila(Generic[T]):
    """Estructura de datos LIFO construida mediante nodos enlazados."""

    def __init__(self) -> None:
        """Inicializa una pila vacía."""
        self._cima: Optional[Nodo[T]] = None
        self._tamano: int = 0

    def apilar(self, dato: T) -> None:
        """Inserta un elemento en la cima de la pila en tiempo O(1)."""
        nuevo = Nodo(dato, self._cima)
        self._cima = nuevo
        self._tamano += 1

    def desapilar(self) -> T:
        """Retira y retorna el elemento de la cima. Lanza IndexError si está vacía."""
        if self._cima is None:
            raise IndexError("No se puede desapilar de una pila vacía.")
        dato = self._cima.dato
        self._cima = self._cima.siguiente
        self._tamano -= 1
        return dato

    def cima(self) -> T:
        """Retorna el elemento de la cima sin retirarlo. Lanza IndexError si está vacía."""
        if self._cima is None:
            raise IndexError("La pila está vacía.")
        return self._cima.dato

    def esta_vacia(self) -> bool:
        """Retorna True si la pila no contiene elementos."""
        return self._tamano == 0

    def __len__(self) -> int:
        """Retorna la cantidad de elementos almacenados en la pila."""
        return self._tamano

    def __str__(self) -> str:
        """Retorna la pila desde la cima hasta la base."""
        if self._cima is None:
            return "Pila vacía"
        resultado = "CIMA -> "
        actual = self._cima
        while actual is not None:
            resultado += str(actual.dato)
            if actual.siguiente is not None:
                resultado += " | "
            actual = actual.siguiente
        return resultado
