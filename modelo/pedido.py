"""Modelo de datos para pedidos y sus estados dentro de DomiRuta."""

from enum import Enum


class EstadoPedido(Enum):
    """Estados posibles en el ciclo de vida de un pedido."""

    EN_ESPERA = "EN_ESPERA"
    ASIGNADO = "ASIGNADO"
    ENTREGADO = "ENTREGADO"
    CANCELADO = "CANCELADO"


class Pedido:
    """Representa un domicilio solicitado por un cliente."""

    def __init__(
        self,
        id_pedido: int,
        codigo_cliente: int,
        descripcion: str,
        valor: float,
        barrio_destino: str,
        urgente: bool = False,
        estado: EstadoPedido = EstadoPedido.EN_ESPERA,
    ) -> None:
        """Inicializa un pedido con sus atributos obligatorios."""
        self.id: int = id_pedido
        self.codigo_cliente: int = codigo_cliente
        self.descripcion: str = descripcion
        self.valor: float = valor
        self.barrio_destino: str = barrio_destino
        self.urgente: bool = urgente
        self.estado: EstadoPedido = estado

    def __eq__(self, otro: object) -> bool:
        """Dos pedidos son iguales si tienen el mismo identificador."""
        if not isinstance(otro, Pedido):
            return False
        return self.id == otro.id

    def __str__(self) -> str:
        """Retorna un resumen legible del pedido."""
        prioridad = "URGENTE" if self.urgente else "NORMAL"
        return (
            f"Pedido #{self.id} | Cliente: {self.codigo_cliente} | "
            f"{self.descripcion} | ${self.valor:,.0f} | "
            f"Destino: {self.barrio_destino} | {prioridad} | [{self.estado.value}]"
        )
