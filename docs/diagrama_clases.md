# Diagrama de Clases — DomiRuta Manizales

```mermaid
classDiagram
    class Nodo~T~ {
        -_dato: T
        -_siguiente: Nodo~T~
        +dato: T
        +siguiente: Nodo~T~
    }

    class ListaEnlazada~T~ {
        -_cabeza: Nodo~T~
        -_cola: Nodo~T~
        -_tamano: int
        +insertar_inicio(dato: T)
        +insertar_final(dato: T)
        +insertar_en(pos: int, dato: T)
        +eliminar(dato: T) bool
        +buscar(dato: T) int
        +obtener(pos: int) T
        +esta_vacia() bool
    }

    class Pila~T~ {
        -_cima: Nodo~T~
        -_tamano: int
        +apilar(dato: T)
        +desapilar() T
        +cima() T
        +esta_vacia() bool
    }

    class Cola~T~ {
        -_frente: Nodo~T~
        -_final: Nodo~T~
        -_tamano: int
        +encolar(dato: T)
        +desencolar() T
        +frente() T
        +eliminar(dato: T) bool
        +esta_vacia() bool
    }

    class ColaPrioridad~T~ {
        -_cola_urgentes: Cola~T~
        -_cola_normales: Cola~T~
        +encolar(dato: T, urgente: bool)
        +desencolar() T
        +frente() T
        +eliminar(dato: T) bool
    }

    class TablaHash~V~ {
        -_capacidad: int
        -_tamano: int
        -_tabla: ListaEnlazada[]
        +insertar(clave: int, valor: V)
        +buscar(clave: int) V
        +eliminar(clave: int) bool
        +factor_carga() float
    }

    class _NodoBST~T~ {
        -_dato: T
        -_izquierdo: _NodoBST~T~
        -_derecho: _NodoBST~T~
    }

    class ArbolBST~T~ {
        -_raiz: _NodoBST~T~
        +insertar(dato: T)
        +buscar(dato: T) T
        +eliminar(dato: T) bool
        +minimo() T
        +maximo() T
        +altura() int
        +contar_nodos() int
        +contar_hojas() int
        +preorden() ListaEnlazada~T~
        +inorden() ListaEnlazada~T~
        +postorden() ListaEnlazada~T~
        +por_niveles() ListaEnlazada~T~
        +obtener_en_rango(inf: T, sup: T) ListaEnlazada~T~
    }

    class EstadoPedido {
        <<enumeration>>
        EN_ESPERA
        ASIGNADO
        ENTREGADO
        CANCELADO
    }

    class Pedido {
        +id: int
        +codigo_cliente: int
        +descripcion: str
        +valor: float
        +barrio_destino: str
        +urgente: bool
        +estado: EstadoPedido
    }

    class Cliente {
        +codigo: int
        +nombre: str
        +telefono: str
        +barrio: str
        +historial: ListaEnlazada~Pedido~
        +agregar_pedido(pedido: Pedido)
    }

    class Operacion {
        +tipo: str
        +dato_afectado: Any
        +estado_anterior: Any
    }

    class GestorPedidos {
        -_clientes: TablaHash~Cliente~
        -_pedidos: TablaHash~Pedido~
        -_cola_espera: ColaPrioridad~Pedido~
        -_pila_operaciones: Pila~Operacion~
        +registrar_cliente(...) Cliente
        +buscar_cliente(codigo: int) Cliente
        +crear_pedido(...) Pedido
        +asignar_siguiente_pedido() Pedido
        +cancelar_pedido(id_pedido: int) bool
        +deshacer() Operacion
    }

    class DirectorioClientes {
        -_arbol: ArbolBST~Cliente~
        +agregar_cliente(cliente: Cliente)
        +reporte_clientes_ordenados() ListaEnlazada~Cliente~
        +reporte_clientes_en_rango(a: int, b: int) ListaEnlazada~Cliente~
    }

    ListaEnlazada *-- Nodo
    Pila *-- Nodo
    Cola *-- Nodo
    ColaPrioridad *-- Cola
    TablaHash *-- ListaEnlazada
    ArbolBST *-- _NodoBST
    ArbolBST ..> ListaEnlazada : retorna recorridos
    ArbolBST ..> Cola : recorrido por niveles
    Pedido --> EstadoPedido
    Cliente *-- ListaEnlazada : historial de pedidos
    GestorPedidos *-- TablaHash
    GestorPedidos *-- ColaPrioridad
    GestorPedidos *-- Pila
    GestorPedidos ..> Operacion
    DirectorioClientes *-- ArbolBST
```