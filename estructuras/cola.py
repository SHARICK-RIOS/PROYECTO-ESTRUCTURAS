"""Implementación desde cero de una Cola (FIFO) genérica usando nodos."""

from __future__ import annotations
from typing import Generic, Iterator, Optional, TypeVar

from estructuras.nodo import Nodo

T = TypeVar("T")


class Cola(Generic[T]):
    """Estructura de datos FIFO construida mediante nodos enlazados."""

    def __init__(self) -> None:
        """Inicializa una cola vacía."""
        self._frente: Optional[Nodo[T]] = None
        self._final: Optional[Nodo[T]] = None
        self._tamano: int = 0

    def encolar(self, dato: T) -> None:
        """Agrega un elemento al final de la cola en tiempo O(1)."""
        nuevo = Nodo(dato)
        if self._frente is None:
            self._frente = nuevo
            self._final = nuevo
        else:
            assert self._final is not None
            self._final.siguiente = nuevo
            self._final = nuevo
        self._tamano += 1

    def encolar_inicio(self, dato: T) -> None:
        """Inserta un elemento al frente (usado al revertir una asignación)."""
        nuevo = Nodo(dato, self._frente)
        self._frente = nuevo
        if self._final is None:
            self._final = nuevo
        self._tamano += 1

    def desencolar(self) -> T:
        """Retira y retorna el elemento del frente. Lanza IndexError si está vacía."""
        if self._frente is None:
            raise IndexError("No se puede desencolar de una cola vacía.")
        dato = self._frente.dato
        self._frente = self._frente.siguiente
        if self._frente is None:
            self._final = None
        self._tamano -= 1
        return dato

    def frente(self) -> T:
        """Retorna el elemento del frente sin retirarlo. Lanza IndexError si está vacía."""
        if self._frente is None:
            raise IndexError("La cola está vacía.")
        return self._frente.dato

    def eliminar(self, dato: T) -> bool:
        """Elimina la primera aparición de dato en la cola (ej. al cancelar pedido)."""
        if self._frente is None:
            return False

        if self._frente.dato == dato:
            self._frente = self._frente.siguiente
            if self._frente is None:
                self._final = None
            self._tamano -= 1
            return True

        anterior = self._frente
        actual = self._frente.siguiente
        while actual is not None:
            if actual.dato == dato:
                anterior.siguiente = actual.siguiente
                if actual is self._final:
                    self._final = anterior
                self._tamano -= 1
                return True
            anterior = actual
            actual = actual.siguiente

        return False

    def esta_vacia(self) -> bool:
        """Retorna True si la cola no contiene elementos."""
        return self._tamano == 0

    def __len__(self) -> int:
        """Retorna la cantidad de elementos en la cola."""
        return self._tamano

    def __iter__(self) -> Iterator[T]:
        """Itera sobre los elementos desde el frente hasta el final."""
        actual = self._frente
        while actual is not None:
            yield actual.dato
            actual = actual.siguiente

    def __str__(self) -> str:
        """Retorna la representación textual de la cola."""
        if self._frente is None:
            return "Cola vacía"
        resultado = ""
        actual = self._frente
        while actual is not None:
            resultado += str(actual.dato)
            if actual.siguiente is not None:
                resultado += " <- "
            actual = actual.siguiente
        return resultado
