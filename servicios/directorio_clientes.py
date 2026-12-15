# servicios/directorio_clientes.py
"""Servicio de directorio ordenado de clientes respaldado por un ArbolBST."""

from typing import Optional

from estructuras.arbol_bst import ArbolBST
from estructuras.lista_enlazada import ListaEnlazada
from modelo.cliente import Cliente


class DirectorioClientes:
    """Administra clientes ordenados por código para reportes y consultas por rango."""

    def __init__(self) -> None:
        """Inicializa el directorio con un Árbol Binario de Búsqueda vacío."""
        self._arbol: ArbolBST[Cliente] = ArbolBST()

    @property
    def arbol(self) -> ArbolBST[Cliente]:
        """Expone el ArbolBST subyacente para inspecciones y recorridos."""
        return self._arbol

    def agregar_cliente(self, cliente: Cliente) -> None:
        """Inserta un cliente en el BST ordenado por su código."""
        self._arbol.insertar(cliente)

    def buscar_por_codigo(self, codigo: int) -> Optional[Cliente]:
        """Busca un cliente por código dentro del árbol binario de búsqueda."""
        clave_busqueda = Cliente(codigo, "", "", "")
        return self._arbol.buscar(clave_busqueda)

    def eliminar_por_codigo(self, codigo: int) -> bool:
        """Elimina un cliente del directorio por su código."""
        clave_busqueda = Cliente(codigo, "", "", "")
        return self._arbol.eliminar(clave_busqueda)

    def reporte_clientes_ordenados(self) -> ListaEnlazada[Cliente]:
        """Genera el listado de todos los clientes ordenados ascendentemente (inorden)."""
        return self._arbol.inorden()

    def reporte_clientes_en_rango(
        self, codigo_inicio: int, codigo_fin: int
    ) -> ListaEnlazada[Cliente]:
        """
        Genera el listado de clientes cuyo código está en [codigo_inicio, codigo_fin]
        utilizando poda de ramas sobre el ArbolBST.
        """
        limite_inf = Cliente(codigo_inicio, "", "", "")
        limite_sup = Cliente(codigo_fin, "", "", "")
        return self._arbol.obtener_en_rango(limite_inf, limite_sup)

    def cliente_codigo_minimo(self) -> Optional[Cliente]:
        """Retorna el cliente con el código más bajo registrado."""
        return self._arbol.minimo()

    def cliente_codigo_maximo(self) -> Optional[Cliente]:
        """Retorna el cliente con el código más alto registrado."""
        return self._arbol.maximo()

    def total_clientes(self) -> int:
        """Retorna la cantidad total de clientes indexados en el árbol."""
        return self._arbol.contar_nodos()
