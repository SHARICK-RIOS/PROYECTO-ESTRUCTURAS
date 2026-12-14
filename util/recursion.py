"""Funciones recursivas obligatorias sobre nodos de ListaEnlazada."""

from typing import Optional, TypeVar

from estructuras.nodo import Nodo
from modelo.pedido import Pedido

T = TypeVar("T")


def sumar_valores(nodo: Optional[Nodo[Pedido]]) -> float:
    """
    Suma recursivamente el valor monetario de todos los pedidos desde 'nodo'.

    Tipo de recursión: Lineal (no de cola), porque la suma con el valor del
    nodo actual se realiza después de resolver la llamada recursiva.
    """
    # Caso base: se llegó al final de la lista enlazada (sin más nodos).
    if nodo is None:
        return 0.0

    # Caso recursivo: valor del pedido actual + suma del resto de la lista.
    return nodo.dato.valor + sumar_valores(nodo.siguiente)


def contar_urgentes(nodo: Optional[Nodo[Pedido]]) -> int:
    """
    Cuenta recursivamente cuántos pedidos urgentes hay desde 'nodo'.

    Tipo de recursión: Lineal (no de cola), ya que suma 1 o 0 al resultado
    devuelto por la llamada recursiva.
    """
    # Caso base: lista vacía o fin de recorrido.
    if nodo is None:
        return 0

    # Caso recursivo: aporte del nodo actual (1 si es urgente, 0 si no) + resto.
    aporte = 1 if nodo.dato.urgente else 0
    return aporte + contar_urgentes(nodo.siguiente)


def buscar_recursivo(nodo: Optional[Nodo[T]], dato: T) -> bool:
    """
    Indica recursivamente si 'dato' se encuentra en la lista iniciada en 'nodo'.

    Tipo de recursión: De cola (lineal), porque la llamada recursiva es la
    última operación de la función sin cálculos pendientes al retornar.
    """
    # Caso base 1: se agotaron los nodos y el dato no fue encontrado.
    if nodo is None:
        return False

    # Caso base 2: el nodo actual contiene el dato buscado.
    if nodo.dato == dato:
        return True

    # Caso recursivo: continuar la búsqueda en el siguiente nodo.
    return buscar_recursivo(nodo.siguiente, dato)


def invertir_lista(nodo: Optional[Nodo[T]]) -> Optional[Nodo[T]]:
    """
    Invierte físicamente los enlaces de una lista simple y retorna la nueva cabeza.

    Tipo de recursión: Lineal (no de cola), ya que al desenrollar la pila de
    llamadas se reasignan los punteros (nodo.siguiente.siguiente = nodo).
    """
    # Caso base: lista vacía o último nodo (será la nueva cabeza).
    if nodo is None or nodo.siguiente is None:
        return nodo

    # Caso recursivo: invertir la sublista a partir del siguiente nodo.
    nueva_cabeza = invertir_lista(nodo.siguiente)

    # Reorientar el enlace del siguiente nodo para que apunte al nodo actual.
    nodo.siguiente.siguiente = nodo
    nodo.siguiente = None
    return nueva_cabeza
