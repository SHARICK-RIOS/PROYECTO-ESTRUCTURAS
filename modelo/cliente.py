"""Modelo de datos para clientes registrados en DomiRuta."""

from estructuras.lista_enlazada import ListaEnlazada
from modelo.pedido import Pedido


class Cliente:
    """Representa un cliente de DomiRuta con su historial de pedidos."""

    def __init__(
        self,
        codigo: int,
        nombre: str,
        telefono: str,
        barrio: str,
    ) -> None:
        """Inicializa un cliente y su lista enlazada de historial de pedidos."""
        self.codigo: int = codigo
        self.nombre: str = nombre
        self.telefono: str = telefono
        self.barrio: str = barrio
        self.historial: ListaEnlazada[Pedido] = ListaEnlazada()

    def agregar_pedido(self, pedido: Pedido) -> None:
        """Agrega un pedido al final del historial del cliente."""
        self.historial.insertar_final(pedido)

    def __eq__(self, otro: object) -> bool:
        """Compara igualdad de clientes únicamente por su código único."""
        if not isinstance(otro, Cliente):
            return False
        return self.codigo == otro.codigo

    def __lt__(self, otro: "Cliente") -> bool:
        """Permite ordenar clientes por código (requisito del ArbolBST)."""
        return self.codigo < otro.codigo

    def __str__(self) -> str:
        """Retorna una línea descriptiva del cliente."""
        return (
            f"[{self.codigo}] {self.nombre} | Tel: {self.telefono} | "
            f"Barrio: {self.barrio} | Pedidos: {len(self.historial)}"
        )