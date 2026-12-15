"""Implementación desde cero de un Árbol Binario de Búsqueda (BST) genérico."""

from __future__ import annotations
from typing import Any, Generic, Optional, Protocol, TypeVar

from estructuras.cola import Cola
from estructuras.lista_enlazada import ListaEnlazada


class Comparable(Protocol):
    """Protocolo para tipos que soportan comparación con el operador '<'."""

    def __lt__(self, otro: Any) -> bool:
        """Retorna True si el objeto actual es estrictamente menor que otro."""
        ...


T = TypeVar("T", bound=Comparable)


class _NodoBST(Generic[T]):
    """Nodo interno de un Árbol Binario de Búsqueda."""

    def __init__(self, dato: T) -> None:
        """Inicializa un nodo hoja con sus referencias izquierda y derecha en None."""
        self._dato: T = dato
        self._izquierdo: Optional[_NodoBST[T]] = None
        self._derecho: Optional[_NodoBST[T]] = None

    @property
    def dato(self) -> T:
        """Retorna el dato almacenado en el nodo."""
        return self._dato

    @dato.setter
    def dato(self, valor: T) -> None:
        """Actualiza el dato almacenado en el nodo."""
        self._dato = valor

    @property
    def izquierdo(self) -> Optional[_NodoBST[T]]:
        """Retorna el hijo izquierdo."""
        return self._izquierdo

    @izquierdo.setter
    def izquierdo(self, nodo: Optional[_NodoBST[T]]) -> None:
        """Actualiza la referencia al hijo izquierdo."""
        self._izquierdo = nodo

    @property
    def derecho(self) -> Optional[_NodoBST[T]]:
        """Retorna el hijo derecho."""
        return self._derecho

    @derecho.setter
    def derecho(self, nodo: Optional[_NodoBST[T]]) -> None:
        """Actualiza la referencia al hijo derecho."""
        self._derecho = nodo


class ArbolBST(Generic[T]):
    """Árbol Binario de Búsqueda genérico con recorridos recursivos y por niveles."""

    def __init__(self) -> None:
        """Inicializa un árbol binario de búsqueda vacío."""
        self._raiz: Optional[_NodoBST[T]] = None

    def esta_vacio(self) -> bool:
        """Retorna True si el árbol no tiene nodos."""
        return self._raiz is None

    def insertar(self, dato: T) -> None:
        """Inserta un elemento manteniendo la propiedad de orden del BST."""
        self._raiz = self._insertar_rec(self._raiz, dato)

    def _insertar_rec(self, nodo: Optional[_NodoBST[T]], dato: T) -> _NodoBST[T]:
        """Inserción recursiva. Si el dato ya existe, actualiza su contenido."""
        if nodo is None:
            return _NodoBST(dato)
        if dato < nodo.dato:
            nodo.izquierdo = self._insertar_rec(nodo.izquierdo, dato)
        elif nodo.dato < dato:
            nodo.derecho = self._insertar_rec(nodo.derecho, dato)
        else:
            nodo.dato = dato
        return nodo

    def buscar(self, dato: T) -> Optional[T]:
        """Busca un elemento en el árbol y retorna el dato almacenado o None."""
        return self._buscar_rec(self._raiz, dato)

    def _buscar_rec(self, nodo: Optional[_NodoBST[T]], dato: T) -> Optional[T]:
        """Búsqueda binaria recursiva en O(h), donde h es la altura del árbol."""
        if nodo is None:
            return None
        if dato < nodo.dato:
            return self._buscar_rec(nodo.izquierdo, dato)
        if nodo.dato < dato:
            return self._buscar_rec(nodo.derecho, dato)
        return nodo.dato

    def eliminar(self, dato: T) -> bool:
        """
        Elimina un elemento cubriendo los 3 casos: hoja, un hijo y dos hijos.
        Retorna True si el elemento existía y fue eliminado.
        """
        if self.buscar(dato) is None:
            return False
        self._raiz = self._eliminar_rec(self._raiz, dato)
        return True

    def _eliminar_rec(
        self, nodo: Optional[_NodoBST[T]], dato: T
    ) -> Optional[_NodoBST[T]]:
        """Eliminación recursiva preservando la propiedad del BST."""
        if nodo is None:
            return None

        if dato < nodo.dato:
            nodo.izquierdo = self._eliminar_rec(nodo.izquierdo, dato)
        elif nodo.dato < dato:
            nodo.derecho = self._eliminar_rec(nodo.derecho, dato)
        else:
            # Caso 1: Nodo hoja (sin hijos)
            if nodo.izquierdo is None and nodo.derecho is None:
                return None
            # Caso 2: Nodo con un solo hijo
            if nodo.izquierdo is None:
                return nodo.derecho
            if nodo.derecho is None:
                return nodo.izquierdo
            # Caso 3: Nodo con dos hijos -> reemplazar por el sucesor inorden
            sucesor = self._minimo_nodo(nodo.derecho)
            nodo.dato = sucesor.dato
            nodo.derecho = self._eliminar_rec(nodo.derecho, sucesor.dato)

        return nodo

    def _minimo_nodo(self, nodo: _NodoBST[T]) -> _NodoBST[T]:
        """Retorna el nodo con el valor mínimo a partir de 'nodo'."""
        actual = nodo
        while actual.izquierdo is not None:
            actual = actual.izquierdo
        return actual

    def minimo(self) -> Optional[T]:
        """Retorna el elemento menor del árbol o None si está vacío."""
        if self._raiz is None:
            return None
        return self._minimo_nodo(self._raiz).dato

    def maximo(self) -> Optional[T]:
        """Retorna el elemento mayor del árbol o None si está vacío."""
        if self._raiz is None:
            return None
        actual = self._raiz
        while actual.derecho is not None:
            actual = actual.derecho
        return actual.dato

    def altura(self) -> int:
        """Retorna la altura del árbol (0 si está vacío, 1 si solo tiene raíz)."""
        return self._altura_rec(self._raiz)

    def _altura_rec(self, nodo: Optional[_NodoBST[T]]) -> int:
        """Cálculo recursivo de la altura sin usar funciones nativas."""
        if nodo is None:
            return 0
        altura_izq = self._altura_rec(nodo.izquierdo)
        altura_der = self._altura_rec(nodo.derecho)
        if altura_izq >= altura_der:
            return 1 + altura_izq
        return 1 + altura_der

    def contar_nodos(self) -> int:
        """Cuenta recursivamente el total de nodos del árbol."""
        return self._contar_nodos_rec(self._raiz)

    def _contar_nodos_rec(self, nodo: Optional[_NodoBST[T]]) -> int:
        """Suma recursivamente 1 por cada nodo no nulo."""
        if nodo is None:
            return 0
        return (
            1
            + self._contar_nodos_rec(nodo.izquierdo)
            + self._contar_nodos_rec(nodo.derecho)
        )

    def contar_hojas(self) -> int:
        """Cuenta recursivamente cuántos nodos hoja (sin hijos) existen."""
        return self._contar_hojas_rec(self._raiz)

    def _contar_hojas_rec(self, nodo: Optional[_NodoBST[T]]) -> int:
        """Retorna 1 si el nodo no tiene hijos, o la suma de hojas de sus subárboles."""
        if nodo is None:
            return 0
        if nodo.izquierdo is None and nodo.derecho is None:
            return 1
        return self._contar_hojas_rec(nodo.izquierdo) + self._contar_hojas_rec(
            nodo.derecho
        )

    def preorden(self) -> ListaEnlazada[T]:
        """Recorrido recursivo Raíz -> Izquierdo -> Derecho."""
        resultado: ListaEnlazada[T] = ListaEnlazada()
        self._preorden_rec(self._raiz, resultado)
        return resultado

    def _preorden_rec(
        self, nodo: Optional[_NodoBST[T]], resultado: ListaEnlazada[T]
    ) -> None:
        if nodo is not None:
            resultado.insertar_final(nodo.dato)
            self._preorden_rec(nodo.izquierdo, resultado)
            self._preorden_rec(nodo.derecho, resultado)

    def inorden(self) -> ListaEnlazada[T]:
        """Recorrido recursivo Izquierdo -> Raíz -> Derecho (retorna orden ascendente)."""
        resultado: ListaEnlazada[T] = ListaEnlazada()
        self._inorden_rec(self._raiz, resultado)
        return resultado

    def _inorden_rec(
        self, nodo: Optional[_NodoBST[T]], resultado: ListaEnlazada[T]
    ) -> None:
        if nodo is not None:
            self._inorden_rec(nodo.izquierdo, resultado)
            resultado.insertar_final(nodo.dato)
            self._inorden_rec(nodo.derecho, resultado)

    def postorden(self) -> ListaEnlazada[T]:
        """Recorrido recursivo Izquierdo -> Derecho -> Raíz."""
        resultado: ListaEnlazada[T] = ListaEnlazada()
        self._postorden_rec(self._raiz, resultado)
        return resultado

    def _postorden_rec(
        self, nodo: Optional[_NodoBST[T]], resultado: ListaEnlazada[T]
    ) -> None:
        if nodo is not None:
            self._postorden_rec(nodo.izquierdo, resultado)
            self._postorden_rec(nodo.derecho, resultado)
            resultado.insertar_final(nodo.dato)

    def por_niveles(self) -> ListaEnlazada[T]:
        """Recorrido en anchura (BFS) utilizando la clase Cola de la Fase 2."""
        resultado: ListaEnlazada[T] = ListaEnlazada()
        if self._raiz is None:
            return resultado

        cola: Cola[_NodoBST[T]] = Cola()
        cola.encolar(self._raiz)
        while not cola.esta_vacia():
            actual = cola.desencolar()
            resultado.insertar_final(actual.dato)
            if actual.izquierdo is not None:
                cola.encolar(actual.izquierdo)
            if actual.derecho is not None:
                cola.encolar(actual.derecho)
        return resultado

    def obtener_en_rango(self, limite_inf: T, limite_sup: T) -> ListaEnlazada[T]:
        """
        Retorna los elementos en el intervalo cerrado [limite_inf, limite_sup]
        en orden ascendente aplicando poda de ramas innecesarias.
        """
        resultado: ListaEnlazada[T] = ListaEnlazada()
        if limite_sup < limite_inf:
            return resultado
        self._rango_rec(self._raiz, limite_inf, limite_sup, resultado)
        return resultado

    def _rango_rec(
        self,
        nodo: Optional[_NodoBST[T]],
        limite_inf: T,
        limite_sup: T,
        resultado: ListaEnlazada[T],
    ) -> None:
        """Visita únicamente las ramas que pueden contener valores dentro de [a, b]."""
        if nodo is None:
            return

        # Poda izquierda: solo baja si existen valores potencialmente >= limite_inf
        if limite_inf < nodo.dato:
            self._rango_rec(nodo.izquierdo, limite_inf, limite_sup, resultado)

        # Inclusión del nodo actual si limite_inf <= nodo.dato <= limite_sup
        if not (nodo.dato < limite_inf) and not (limite_sup < nodo.dato):
            resultado.insertar_final(nodo.dato)

        # Poda derecha: solo baja si existen valores potencialmente <= limite_sup
        if nodo.dato < limite_sup:
            self._rango_rec(nodo.derecho, limite_inf, limite_sup, resultado)

    def __len__(self) -> int:
        """Retorna el total de nodos del árbol."""
        return self.contar_nodos()
