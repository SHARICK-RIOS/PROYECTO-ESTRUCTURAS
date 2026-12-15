"""Servicio central que coordina clientes, pedidos, cola de prioridad y deshacer."""

from typing import Optional

from estructuras.cola_prioridad import ColaPrioridad
from estructuras.pila import Pila
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente
from modelo.operacion import Operacion
from modelo.pedido import EstadoPedido, Pedido


class GestorPedidos:
    """Gestiona el ciclo completo de clientes y pedidos en DomiRuta."""

    def __init__(self) -> None:
        """Inicializa las estructuras propias del gestor sin usar colecciones nativas."""
        self._clientes: TablaHash[Cliente] = TablaHash()
        self._pedidos: TablaHash[Pedido] = TablaHash()
        self._cola_espera: ColaPrioridad[Pedido] = ColaPrioridad()
        self._pila_operaciones: Pila[Operacion] = Pila()
        self._siguiente_id_pedido: int = 1

    @property
    def cola_espera(self) -> ColaPrioridad[Pedido]:
        """Retorna la cola de prioridad de pedidos pendientes."""
        return self._cola_espera

    @property
    def tabla_clientes(self) -> TablaHash[Cliente]:
        """Retorna la tabla hash de clientes registrados."""
        return self._clientes

    def registrar_cliente(
        self, codigo: int, nombre: str, telefono: str, barrio: str
    ) -> Optional[Cliente]:
        """Registra un nuevo cliente en la tabla hash. Retorna None si el código ya existe."""
        if self._clientes.buscar(codigo) is not None:
            return None
        cliente = Cliente(codigo, nombre, telefono, barrio)
        self._clientes.insertar(codigo, cliente)
        return cliente

    def buscar_cliente(self, codigo: int) -> Optional[Cliente]:
        """Busca un cliente por código en O(1) promedio mediante la TablaHash."""
        return self._clientes.buscar(codigo)

    def buscar_pedido(self, id_pedido: int) -> Optional[Pedido]:
        """Busca un pedido por su identificador en la TablaHash de pedidos."""
        return self._pedidos.buscar(id_pedido)

    def crear_pedido(
        self,
        codigo_cliente: int,
        descripcion: str,
        valor: float,
        barrio_destino: str,
        urgente: bool = False,
    ) -> Optional[Pedido]:
        """Crea un pedido, lo agrega al historial, a la cola de prioridad y a la pila."""
        cliente = self._clientes.buscar(codigo_cliente)
        if cliente is None:
            return None

        pedido = Pedido(
            id_pedido=self._siguiente_id_pedido,
            codigo_cliente=codigo_cliente,
            descripcion=descripcion,
            valor=valor,
            barrio_destino=barrio_destino,
            urgente=urgente,
            estado=EstadoPedido.EN_ESPERA,
        )
        self._siguiente_id_pedido += 1

        cliente.agregar_pedido(pedido)
        self._pedidos.insertar(pedido.id, pedido)
        self._cola_espera.encolar(pedido, urgente=pedido.urgente)
        self._pila_operaciones.apilar(Operacion("CREAR_PEDIDO", pedido, None))
        return pedido

    def asignar_siguiente_pedido(self) -> Optional[Pedido]:
        """Desencola el siguiente pedido según prioridad y cambia su estado a ASIGNADO."""
        if self._cola_espera.esta_vacia():
            return None

        pedido = self._cola_espera.desencolar()
        estado_anterior = pedido.estado
        pedido.estado = EstadoPedido.ASIGNADO
        self._pila_operaciones.apilar(
            Operacion("ASIGNAR_PEDIDO", pedido, estado_anterior)
        )
        return pedido

    def cancelar_pedido(self, id_pedido: int) -> bool:
        """Cancela un pedido existente, lo saca de la cola si esperaba y registra la operación."""
        pedido = self._pedidos.buscar(id_pedido)
        if pedido is None:
            return False
        if pedido.estado == EstadoPedido.CANCELADO or pedido.estado == EstadoPedido.ENTREGADO:
            return False

        estado_anterior = pedido.estado
        if estado_anterior == EstadoPedido.EN_ESPERA:
            self._cola_espera.eliminar(pedido)

        pedido.estado = EstadoPedido.CANCELADO
        self._pila_operaciones.apilar(
            Operacion("CANCELAR_PEDIDO", pedido, estado_anterior)
        )
        return True

    def cambiar_estado_pedido(self, id_pedido: int, nuevo_estado: EstadoPedido) -> bool:
        """Cambia el estado de un pedido (ej. ASIGNADO -> ENTREGADO) y apila la operación."""
        pedido = self._pedidos.buscar(id_pedido)
        if pedido is None or pedido.estado == nuevo_estado:
            return False

        estado_anterior = pedido.estado
        if estado_anterior == EstadoPedido.EN_ESPERA:
            self._cola_espera.eliminar(pedido)
        elif nuevo_estado == EstadoPedido.EN_ESPERA:
            self._cola_espera.encolar(pedido, urgente=pedido.urgente)

        pedido.estado = nuevo_estado
        self._pila_operaciones.apilar(
            Operacion("CAMBIAR_ESTADO", pedido, estado_anterior)
        )
        return True

    def deshacer(self) -> Optional[Operacion]:
        """Revierte la última operación registrada en la pila y la retorna (o None si vacía)."""
        if self._pila_operaciones.esta_vacia():
            return None

        operacion = self._pila_operaciones.desapilar()
        pedido: Pedido = operacion.dato_afectado

        if operacion.tipo == "CREAR_PEDIDO":
            self._cola_espera.eliminar(pedido)
            self._pedidos.eliminar(pedido.id)
            cliente = self._clientes.buscar(pedido.codigo_cliente)
            if cliente is not None:
                cliente.historial.eliminar(pedido)

        elif operacion.tipo == "CANCELAR_PEDIDO":
            pedido.estado = operacion.estado_anterior
            if operacion.estado_anterior == EstadoPedido.EN_ESPERA:
                self._cola_espera.encolar(pedido, urgente=pedido.urgente)

        elif operacion.tipo == "ASIGNAR_PEDIDO":
            pedido.estado = operacion.estado_anterior
            self._cola_espera.encolar_inicio(pedido, urgente=pedido.urgente)

        elif operacion.tipo == "CAMBIAR_ESTADO":
            estado_actual = pedido.estado
            pedido.estado = operacion.estado_anterior
            if (
                operacion.estado_anterior == EstadoPedido.EN_ESPERA
                and estado_actual != EstadoPedido.EN_ESPERA
            ):
                self._cola_espera.encolar(pedido, urgente=pedido.urgente)
            elif (
                estado_actual == EstadoPedido.EN_ESPERA
                and operacion.estado_anterior != EstadoPedido.EN_ESPERA
            ):
                self._cola_espera.eliminar(pedido)

        return operacion
