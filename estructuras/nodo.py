# estructuras/nodo.py
"""Módulo que define la clase genérica Nodo para estructuras enlazadas."""

from __future__ import annotations
from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class Nodo(Generic[T]):
    """Representa un nodo individual de una estructura de datos enlazada."""

    def __init__(self, dato: T, siguiente: Optional[Nodo[T]] = None) -> None:
        """Inicializa el nodo con su dato y la referencia al siguiente nodo."""
        self._dato: T = dato
        self._siguiente: Optional[Nodo[T]] = siguiente

    @property
    def dato(self) -> T:
        """Retorna el dato almacenado en el nodo."""
        return self._dato

    @dato.setter
    def dato(self, valor: T) -> None:
        """Actualiza el dato almacenado en el nodo."""
        self._dato = valor

    @property
    def siguiente(self) -> Optional[Nodo[T]]:
        """Retorna la referencia al siguiente nodo o None si es el último."""
        return self._siguiente

    @siguiente.setter
    def siguiente(self, nodo: Optional[Nodo[T]]) -> None:
        """Actualiza el enlace hacia el siguiente nodo."""
        self._siguiente = nodo

    def __str__(self) -> str:
        """Retorna la representación textual del dato contenido."""
        return str(self._dato)
