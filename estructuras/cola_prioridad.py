"""Implementación de Cola de Prioridad (urgente vs. normal) usando dos Colas."""

from __future__ import annotations
from typing import Generic, Iterator, TypeVar

from estructuras.cola import Cola

T = TypeVar("T")


class ColaPrioridad(Generic[T]):
    """
    Cola de prioridad con dos niveles (urgente y normal).

    Decisión de diseño: se implementa mediante dos instancias internas de Cola
    (_cola_urgentes y _cola_normales) para garantizar inserción y extracción en
    O(1) y respeto estricto del orden FIFO dentro de cada prioridad.
    """

    def __init__(self) -> None:
        """Inicializa las dos colas internas vacías."""
        self._cola_urgentes: Cola[T] = Cola()
        self._cola_normales: Cola[T] = Cola()

    def encolar(self, dato: T, urgente: bool = False) -> None:
        """Encola el elemento en la cola correspondiente según su prioridad en O(1)."""
        if urgente:
            self._cola_urgentes.encolar(dato)
        else:
            self._cola_normales.encolar(dato)

    def encolar_inicio(self, dato: T, urgente: bool = False) -> None:
        """Reinserta un elemento al frente de su cola (útil para deshacer asignación)."""
        if urgente:
            self._cola_urgentes.encolar_inicio(dato)
        else:
            self._cola_normales.encolar_inicio(dato)

    def desencolar(self) -> T:
        """Atiende primero la cola de urgentes y luego la normal. Lanza IndexError si vacía."""
        if not self._cola_urgentes.esta_vacia():
            return self._cola_urgentes.desencolar()
        if not self._cola_normales.esta_vacia():
            return self._cola_normales.desencolar()
        raise IndexError("No se puede desencolar de una cola de prioridad vacía.")

    def frente(self) -> T:
        """Retorna el siguiente elemento a atender sin retirarlo."""
        if not self._cola_urgentes.esta_vacia():
            return self._cola_urgentes.frente()
        if not self._cola_normales.esta_vacia():
            return self._cola_normales.frente()
        raise IndexError("La cola de prioridad está vacía.")

    def eliminar(self, dato: T) -> bool:
        """Elimina un elemento específico buscándolo en urgentes y luego en normales."""
        if self._cola_urgentes.eliminar(dato):
            return True
        return self._cola_normales.eliminar(dato)

    def esta_vacia(self) -> bool:
        """Retorna True si ambas colas internas están vacías."""
        return self._cola_urgentes.esta_vacia() and self._cola_normales.esta_vacia()

    def __len__(self) -> int:
        """Retorna el total de elementos en espera (urgentes + normales)."""
        return len(self._cola_urgentes) + len(self._cola_normales)

    def __iter__(self) -> Iterator[T]:
        """Recorre primero los elementos urgentes y luego los normales en orden FIFO."""
        for dato in self._cola_urgentes:
            yield dato
        for dato in self._cola_normales:
            yield dato

    def __str__(self) -> str:
        """Retorna una vista resumida de ambas colas de prioridad."""
        return (
            f"Urgentes ({len(self._cola_urgentes)}): {self._cola_urgentes}\n"
            f"Normales ({len(self._cola_normales)}): {self._cola_normales}"
        )
