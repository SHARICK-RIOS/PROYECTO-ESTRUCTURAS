"""Implementación desde cero de una Tabla Hash con llave entera y encadenamiento."""

from __future__ import annotations
from typing import Generic, Iterator, Optional, TypeVar

from estructuras.lista_enlazada import ListaEnlazada

V = TypeVar("V")


class _EntradaHash(Generic[V]):
    """Almacena un par clave-valor sin usar tuplas ni diccionarios nativos."""

    def __init__(self, clave: int, valor: Optional[V] = None) -> None:
        """Inicializa la entrada con su clave entera y su valor asociado."""
        self._clave: int = clave
        self._valor: Optional[V] = valor

    @property
    def clave(self) -> int:
        """Retorna la clave entera de la entrada."""
        return self._clave

    @property
    def valor(self) -> Optional[V]:
        """Retorna el valor almacenado."""
        return self._valor

    @valor.setter
    def valor(self, nuevo_valor: V) -> None:
        """Actualiza el valor asociado a la clave."""
        self._valor = nuevo_valor

    def __eq__(self, otro: object) -> bool:
        """Dos entradas coinciden si tienen la misma clave entera."""
        if not isinstance(otro, _EntradaHash):
            return False
        return self._clave == otro._clave


class TablaHash(Generic[V]):
    """
    Tabla Hash de claves enteras con manejo de colisiones por encadenamiento
    (usando ListaEnlazada) y redimensionamiento automático al superar 0.75.
    """

    def __init__(self, capacidad_inicial: int = 11) -> None:
        """Inicializa la tabla con un arreglo fijo de tamaño primo (por defecto 11)."""
        if capacidad_inicial < 2:
            raise ValueError("La capacidad inicial debe ser al menos 2.")
        self._capacidad: int = capacidad_inicial
        self._tamano: int = 0
        # Única excepción permitida por las reglas: arreglo de tamaño fijo por índice
        self._tabla: list[Optional[ListaEnlazada[_EntradaHash[V]]]] = [
            None
        ] * self._capacidad

    @property
    def capacidad(self) -> int:
        """Retorna la capacidad actual (número de cubetas) de la tabla."""
        return self._capacidad

    def _funcion_hash(self, clave: int) -> int:
        """Calcula el índice de cubeta mediante módulo: clave % capacidad."""
        return clave % self._capacidad

    def _es_primo(self, numero: int) -> bool:
        """Verifica si un número entero es primo."""
        if numero < 2:
            return False
        if numero == 2:
            return True
        if numero % 2 == 0:
            return False
        divisor = 3
        while divisor * divisor <= numero:
            if numero % divisor == 0:
                return False
            divisor += 2
        return True

    def _siguiente_primo(self, desde: int) -> int:
        """Encuentra el menor número primo mayor o igual que 'desde'."""
        candidato = desde if desde % 2 != 0 else desde + 1
        while not self._es_primo(candidato):
            candidato += 2
        return candidato

    def factor_carga(self) -> float:
        """Retorna el factor de carga actual (elementos / capacidad)."""
        return self._tamano / self._capacidad

    def _insertar_sin_redimensionar(self, clave: int, valor: V) -> None:
        """Inserta o actualiza una entrada en el arreglo actual sin disparar resize."""
        indice = self._funcion_hash(clave)
        cubeta = self._tabla[indice]

        if cubeta is None:
            cubeta = ListaEnlazada()
            self._tabla[indice] = cubeta

        actual = cubeta.cabeza
        while actual is not None:
            if actual.dato.clave == clave:
                actual.dato.valor = valor
                return
            actual = actual.siguiente

        cubeta.insertar_final(_EntradaHash(clave, valor))
        self._tamano += 1

    def _redimensionar(self) -> None:
        """Duplica la capacidad al siguiente primo y reubica todos los elementos."""
        tabla_anterior = self._tabla
        capacidad_anterior = self._capacidad

        self._capacidad = self._siguiente_primo(self._capacidad * 2)
        self._tabla = [None] * self._capacidad
        self._tamano = 0

        for i in range(capacidad_anterior):
            cubeta = tabla_anterior[i]
            if cubeta is not None:
                actual = cubeta.cabeza
                while actual is not None:
                    entrada = actual.dato
                    assert entrada.valor is not None
                    self._insertar_sin_redimensionar(entrada.clave, entrada.valor)
                    actual = actual.siguiente

    def insertar(self, clave: int, valor: V) -> None:
        """Inserta o actualiza (clave, valor) y redimensiona si factor_carga > 0.75."""
        self._insertar_sin_redimensionar(clave, valor)
        if self.factor_carga() > 0.75:
            self._redimensionar()

    def buscar(self, clave: int) -> Optional[V]:
        """Busca un valor por su clave entera. Retorna None si no existe."""
        indice = self._funcion_hash(clave)
        cubeta = self._tabla[indice]
        if cubeta is None:
            return None

        actual = cubeta.cabeza
        while actual is not None:
            if actual.dato.clave == clave:
                return actual.dato.valor
            actual = actual.siguiente
        return None

    def eliminar(self, clave: int) -> bool:
        """Elimina la entrada asociada a clave. Retorna True si fue eliminada."""
        indice = self._funcion_hash(clave)
        cubeta = self._tabla[indice]
        if cubeta is None:
            return False

        eliminado = cubeta.eliminar(_EntradaHash(clave, None))
        if eliminado:
            self._tamano -= 1
        return eliminado

    def obtener_cubeta(self, indice: int) -> Optional[ListaEnlazada[_EntradaHash[V]]]:
        """Retorna la lista enlazada de la cubeta solicitada (útil para inspección y pruebas)."""
        if indice < 0 or indice >= self._capacidad:
            raise IndexError(f"Índice de cubeta {indice} fuera de rango.")
        return self._tabla[indice]

    def __len__(self) -> int:
        """Retorna la cantidad total de elementos almacenados."""
        return self._tamano

    def __iter__(self) -> Iterator[V]:
        """Itera sobre todos los valores almacenados en la tabla."""
        for i in range(self._capacidad):
            cubeta = self._tabla[i]
            if cubeta is not None:
                actual = cubeta.cabeza
                while actual is not None:
                    assert actual.dato.valor is not None
                    yield actual.dato.valor
                    actual = actual.siguiente
