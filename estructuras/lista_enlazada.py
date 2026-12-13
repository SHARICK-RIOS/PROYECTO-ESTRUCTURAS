"""Implementación desde cero de una lista enlazada simple genérica."""

from __future__ import annotations
from typing import Generic, Iterator, Optional, TypeVar

from estructuras.nodo import Nodo

T = TypeVar("T")


class ListaEnlazada(Generic[T]):
    """Lista enlazada simple con referencias a la cabeza y a la cola."""

    def __init__(self) -> None:
        """Inicializa una lista enlazada vacía."""
        self._cabeza: Optional[Nodo[T]] = None
        self._cola: Optional[Nodo[T]] = None
        self._tamano: int = 0

    @property
    def cabeza(self) -> Optional[Nodo[T]]:
        """Retorna el primer nodo de la lista (útil para funciones recursivas)."""
        return self._cabeza

    def establecer_cabeza(self, nueva_cabeza: Optional[Nodo[T]]) -> None:
        """Reemplaza la cabeza y sincroniza la referencia a la cola y el tamaño."""
        self._cabeza = nueva_cabeza
        self._cola = None
        self._tamano = 0
        actual = self._cabeza
        while actual is not None:
            self._cola = actual
            self._tamano += 1
            actual = actual.siguiente

    def esta_vacia(self) -> bool:
        """Retorna True si la lista no contiene elementos."""
        return self._tamano == 0

    def insertar_inicio(self, dato: T) -> None:
        """Inserta un nuevo elemento al inicio de la lista en tiempo O(1)."""
        nuevo = Nodo(dato, self._cabeza)
        self._cabeza = nuevo
        if self._cola is None:
            self._cola = nuevo
        self._tamano += 1

    def insertar_final(self, dato: T) -> None:
        """Inserta un nuevo elemento al final usando la referencia _cola en O(1)."""
        nuevo = Nodo(dato)
        if self._cabeza is None:
            self._cabeza = nuevo
            self._cola = nuevo
        else:
            assert self._cola is not None
            self._cola.siguiente = nuevo
            self._cola = nuevo
        self._tamano += 1

    def insertar_en(self, pos: int, dato: T) -> None:
        """Inserta un elemento en la posición indicada (0 <= pos <= tamaño)."""
        if pos < 0 or pos > self._tamano:
            raise IndexError(f"Posición {pos} fuera de rango (0..{self._tamano}).")
        if pos == 0:
            self.insertar_inicio(dato)
            return
        if pos == self._tamano:
            self.insertar_final(dato)
            return

        anterior = self._cabeza
        for _ in range(pos - 1):
            assert anterior is not None
            anterior = anterior.siguiente

        assert anterior is not None
        nuevo = Nodo(dato, anterior.siguiente)
        anterior.siguiente = nuevo
        self._tamano += 1

    def eliminar(self, dato: T) -> bool:
        """Elimina la primera coincidencia de dato. Retorna True si lo eliminó."""
        if self._cabeza is None:
            return False

        # Caso 1: El dato está en la cabeza
        if self._cabeza.dato == dato:
            self._cabeza = self._cabeza.siguiente
            if self._cabeza is None:
                self._cola = None
            self._tamano -= 1
            return True

        # Caso 2: El dato está en un nodo intermedio o en la cola
        anterior = self._cabeza
        actual = self._cabeza.siguiente
        while actual is not None:
            if actual.dato == dato:
                anterior.siguiente = actual.siguiente
                if actual is self._cola:
                    self._cola = anterior
                self._tamano -= 1
                return True
            anterior = actual
            actual = actual.siguiente

        return False

    def buscar(self, dato: T) -> int:
        """Retorna el índice de la primera aparición de dato, o -1 si no existe."""
        actual = self._cabeza
        indice = 0
        while actual is not None:
            if actual.dato == dato:
                return indice
            actual = actual.siguiente
            indice += 1
        return -1

    def obtener(self, pos: int) -> T:
        """Retorna el dato en la posición pos. Lanza IndexError si no es válida."""
        if pos < 0 or pos >= self._tamano:
            raise IndexError(f"Posición {pos} inválida para tamaño {self._tamano}.")
        actual = self._cabeza
        for _ in range(pos):
            assert actual is not None
            actual = actual.siguiente
        assert actual is not None
        return actual.dato

    def __len__(self) -> int:
        """Retorna la cantidad de elementos almacenados en la lista."""
        return self._tamano

    def __iter__(self) -> Iterator[T]:
        """Permite recorrer los elementos de la lista sin usar colecciones nativas."""
        actual = self._cabeza
        while actual is not None:
            yield actual.dato
            actual = actual.siguiente

    def __str__(self) -> str:
        """Retorna la lista formateada como 'a -> b -> c'."""
        if self._cabeza is None:
            return "Lista vacía"
        resultado = ""
        actual = self._cabeza
        while actual is not None:
            resultado += str(actual.dato)
            if actual.siguiente is not None:
                resultado += " -> "
            actual = actual.siguiente
        return resultado
