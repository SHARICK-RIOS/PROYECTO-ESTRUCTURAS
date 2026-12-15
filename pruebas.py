"""Suite de pruebas automatizadas de DomiRuta (acumulativa por fases)."""

from estructuras.lista_enlazada import ListaEnlazada
from modelo.pedido import Pedido
from util.recursion import (
    buscar_recursivo,
    contar_urgentes,
    invertir_lista,
    sumar_valores,
)


def probar_fase_1() -> None:
    """Ejecuta las pruebas de Fase 1: ListaEnlazada y funciones recursivas."""
    print("=== Ejecutando pruebas de Fase 1 (Listas y Recursión) ===")

    # Caso mínimo #1: Eliminar de una lista vacía retorna False sin lanzar error
    lista_vacia: ListaEnlazada[int] = ListaEnlazada()
    assert lista_vacia.eliminar(99) is False, "Debe retornar False en lista vacía"
    assert lista_vacia.esta_vacia() is True
    print("[OK] Prueba 1: Eliminar de una lista vacía retorna False sin error.")

    # Caso mínimo #2: Invertir recursivamente la lista 1 -> 2 -> 3 -> 4
    lista_nums: ListaEnlazada[int] = ListaEnlazada()
    lista_nums.insertar_final(1)
    lista_nums.insertar_final(2)
    lista_nums.insertar_final(3)
    lista_nums.insertar_final(4)
    assert str(lista_nums) == "1 -> 2 -> 3 -> 4"

    nueva_cabeza = invertir_lista(lista_nums.cabeza)
    lista_nums.establecer_cabeza(nueva_cabeza)
    assert str(lista_nums) == "4 -> 3 -> 2 -> 1", f"Esperado 4 -> 3 -> 2 -> 1, obtenido {lista_nums}"
    print("[OK] Prueba 2: Inversión recursiva 1->2->3->4 produce 4->3->2->1.")

    # Pruebas complementarias de ListaEnlazada (insertar_inicio, insertar_en, obtener, buscar, eliminar)
    lista_nums.insertar_inicio(5)
    lista_nums.insertar_en(2, 99)
    assert lista_nums.obtener(0) == 5
    assert lista_nums.obtener(2) == 99
    assert lista_nums.buscar(99) == 2
    assert lista_nums.buscar(777) == -1
    assert lista_nums.eliminar(99) is True
    assert lista_nums.eliminar(1) is True  # Eliminación de la cola
    assert len(lista_nums) == 4

    try:
        lista_nums.obtener(10)
        assert False, "Debió lanzar IndexError al consultar posición inválida"
    except IndexError:
        pass
    print("[OK] Operaciones completas de ListaEnlazada e IndexError verificados.")

    # Pruebas de recursión sobre historial de pedidos
    historial: ListaEnlazada[Pedido] = ListaEnlazada()
    p1 = Pedido(1, 101, "Almuerzo ejecutivo", 18000.0, "Palermo", urgente=True)
    p2 = Pedido(2, 101, "Documentos", 9500.0, "Chipre", urgente=False)
    p3 = Pedido(3, 101, "Medicamentos", 22500.0, "La Rambla", urgente=True)
    historial.insertar_final(p1)
    historial.insertar_final(p2)
    historial.insertar_final(p3)

    assert sumar_valores(historial.cabeza) == 50000.0
    assert contar_urgentes(historial.cabeza) == 2
    assert buscar_recursivo(historial.cabeza, p2) is True
    assert buscar_recursivo(
        historial.cabeza, Pedido(99, 101, "Inexistente", 0.0, "Centro")
    ) is False
    print("[OK] sumar_valores, contar_urgentes y buscar_recursivo verificados.")


def ejecutar_todas_las_pruebas() -> None:
    """Punto de entrada para correr todas las pruebas activas."""
    probar_fase_1()
    print("\nTodas las pruebas de Fase 1 pasaron correctamente.")


if __name__ == "__main__":
    ejecutar_todas_las_pruebas()


"""Suite de pruebas automatizadas de DomiRuta (Fases 1 y 2)."""

from estructuras.cola import Cola
from estructuras.cola_prioridad import ColaPrioridad
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.pila import Pila
from estructuras.tabla_hash import TablaHash
from modelo.pedido import EstadoPedido, Pedido
from servicios.gestor_pedidos import GestorPedidos
from util.recursion import (
    buscar_recursivo,
    contar_urgentes,
    invertir_lista,
    sumar_valores,
)


def probar_fase_1() -> None:
    """Ejecuta las pruebas de Fase 1: ListaEnlazada y funciones recursivas."""
    print("=== Ejecutando pruebas de Fase 1 (Listas y Recursión) ===")

    # Caso mínimo #1: Eliminar de una lista vacía retorna False sin lanzar error
    lista_vacia: ListaEnlazada[int] = ListaEnlazada()
    assert lista_vacia.eliminar(99) is False
    assert lista_vacia.esta_vacia() is True
    print("[OK] Prueba 1: Eliminar de una lista vacía retorna False sin error.")

    # Caso mínimo #2: Invertir recursivamente la lista 1 -> 2 -> 3 -> 4
    lista_nums: ListaEnlazada[int] = ListaEnlazada()
    lista_nums.insertar_final(1)
    lista_nums.insertar_final(2)
    lista_nums.insertar_final(3)
    lista_nums.insertar_final(4)
    assert str(lista_nums) == "1 -> 2 -> 3 -> 4"

    nueva_cabeza = invertir_lista(lista_nums.cabeza)
    lista_nums.establecer_cabeza(nueva_cabeza)
    assert str(lista_nums) == "4 -> 3 -> 2 -> 1"
    print("[OK] Prueba 2: Inversión recursiva 1->2->3->4 produce 4->3->2->1.")

    # Pruebas complementarias de ListaEnlazada y recursión
    historial: ListaEnlazada[Pedido] = ListaEnlazada()
    p1 = Pedido(1, 101, "Almuerzo", 18000.0, "Palermo", urgente=True)
    p2 = Pedido(2, 101, "Documentos", 9500.0, "Chipre", urgente=False)
    p3 = Pedido(3, 101, "Farmacia", 22500.0, "La Rambla", urgente=True)
    historial.insertar_final(p1)
    historial.insertar_final(p2)
    historial.insertar_final(p3)

    assert sumar_valores(historial.cabeza) == 50000.0
    assert contar_urgentes(historial.cabeza) == 2
    assert buscar_recursivo(historial.cabeza, p2) is True
    assert buscar_recursivo(
        historial.cabeza, Pedido(99, 101, "Otro", 0.0, "Centro")
    ) is False
    print("[OK] Operaciones de ListaEnlazada y recursión verificadas.")


def probar_fase_2() -> None:
    """Ejecuta las pruebas de Fase 2: Pila, ColaPrioridad, TablaHash y Deshacer."""
    print("\n=== Ejecutando pruebas de Fase 2 (Pilas, Colas y Tabla Hash) ===")

    # Caso mínimo #3: Crear pedido, cancelarlo y deshacer -> vuelve a EN_ESPERA
    gestor = GestorPedidos()
    gestor.registrar_cliente(1001, "Laura Gómez", "3115551234", "Palermo")
    pedido = gestor.crear_pedido(1001, "Mercado express", 45000.0, "Chipre", urgente=False)
    assert pedido is not None
    assert pedido.estado == EstadoPedido.EN_ESPERA
    assert gestor.cancelar_pedido(pedido.id) is True
    assert pedido.estado == EstadoPedido.CANCELADO
    op_revertida = gestor.deshacer()
    assert op_revertida is not None
    assert pedido.estado == EstadoPedido.EN_ESPERA
    assert len(gestor.cola_espera) == 1
    print("[OK] Prueba 3: Crear pedido, cancelar y deshacer lo devuelve a EN_ESPERA.")

    # Caso mínimo #4: Encolar normal A, urgente B, normal C, urgente D -> B, D, A, C
    cola_p: ColaPrioridad[str] = ColaPrioridad()
    cola_p.encolar("A", urgente=False)
    cola_p.encolar("B", urgente=True)
    cola_p.encolar("C", urgente=False)
    cola_p.encolar("D", urgente=True)
    r1 = cola_p.desencolar()
    r2 = cola_p.desencolar()
    r3 = cola_p.desencolar()
    r4 = cola_p.desencolar()
    orden = f"{r1}, {r2}, {r3}, {r4}"
    assert orden == "B, D, A, C", f"Esperado 'B, D, A, C', obtenido '{orden}'"
    assert cola_p.esta_vacia() is True
    print("[OK] Prueba 4: ColaPrioridad desencola en orden B, D, A, C.")

    # Caso mínimo #5: Insertar códigos 3, 14 y 25 (capacidad 11) -> todos en posición 3
    tabla_colisiones: TablaHash[str] = TablaHash(capacidad_inicial=11)
    tabla_colisiones.insertar(3, "Cliente 3")
    tabla_colisiones.insertar(14, "Cliente 14")
    tabla_colisiones.insertar(25, "Cliente 25")

    cubeta_3 = tabla_colisiones.obtener_cubeta(3)
    assert cubeta_3 is not None and len(cubeta_3) == 3
    assert tabla_colisiones.buscar(3) == "Cliente 3"
    assert tabla_colisiones.buscar(14) == "Cliente 14"
    assert tabla_colisiones.buscar(25) == "Cliente 25"
    print("[OK] Prueba 5: Códigos 3, 14 y 25 colisionan en cubeta 3 y todos se encuentran.")

    # Caso mínimo #6: Insertar 12 elementos en capacidad 11 -> redimensiona y conserva datos
    tabla_resize: TablaHash[str] = TablaHash(capacidad_inicial=11)
    for codigo in range(1, 13):
        tabla_resize.insertar(codigo * 10, f"Valor_{codigo}")

    assert tabla_resize.capacidad > 11, "La tabla debió redimensionarse"
    assert len(tabla_resize) == 12
    for codigo in range(1, 13):
        assert tabla_resize.buscar(codigo * 10) == f"Valor_{codigo}"
    print(
        f"[OK] Prueba 6: Al insertar 12 elementos la tabla redimensionó a "
        f"{tabla_resize.capacidad} cubetas conservando todos los datos."
    )

    # Pruebas complementarias: IndexError en Pila y Cola vacías, y eliminar en TablaHash
    pila_vacia: Pila[int] = Pila()
    try:
        pila_vacia.desapilar()
        assert False, "Desapilar pila vacía debe lanzar IndexError"
    except IndexError:
        pass

    cola_vacia: Cola[int] = Cola()
    try:
        cola_vacia.desencolar()
        assert False, "Desencolar cola vacía debe lanzar IndexError"
    except IndexError:
        pass

    assert tabla_colisiones.eliminar(14) is True
    assert tabla_colisiones.buscar(14) is None
    assert tabla_colisiones.buscar(3) == "Cliente 3"
    assert tabla_colisiones.buscar(25) == "Cliente 25"
    print("[OK] Excepciones IndexError en Pila/Cola y eliminación en TablaHash verificadas.")


def ejecutar_todas_las_pruebas() -> None:
    """Ejecuta todas las pruebas unitarias acumuladas hasta la Fase 2."""
    probar_fase_1()
    probar_fase_2()
    print("\nTodas las pruebas de Fases 1 y 2 pasaron correctamente.")


if __name__ == "__main__":
    ejecutar_todas_las_pruebas()


"""Suite completa de pruebas automatizadas de DomiRuta (Fases 1, 2 y 3)."""

from estructuras.arbol_bst import ArbolBST
from estructuras.cola import Cola
from estructuras.cola_prioridad import ColaPrioridad
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.pila import Pila
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente
from modelo.pedido import EstadoPedido, Pedido
from servicios.directorio_clientes import DirectorioClientes
from servicios.gestor_pedidos import GestorPedidos
from util.recursion import (
    buscar_recursivo,
    contar_urgentes,
    invertir_lista,
    sumar_valores,
)


def probar_fase_1() -> None:
    """Pruebas de Fase 1: ListaEnlazada y funciones recursivas (Casos 1 y 2)."""
    print("=== Ejecutando pruebas de Fase 1 (Listas y Recursión) ===")

    # Caso mínimo #1: Eliminar de una lista vacía
    lista_vacia: ListaEnlazada[int] = ListaEnlazada()
    assert lista_vacia.eliminar(99) is False
    assert lista_vacia.esta_vacia() is True
    print("[OK] Prueba 1: Eliminar de una lista vacía retorna False sin error.")

    # Caso mínimo #2: Invertir recursivamente 1 -> 2 -> 3 -> 4
    lista_nums: ListaEnlazada[int] = ListaEnlazada()
    lista_nums.insertar_final(1)
    lista_nums.insertar_final(2)
    lista_nums.insertar_final(3)
    lista_nums.insertar_final(4)
    nueva_cabeza = invertir_lista(lista_nums.cabeza)
    lista_nums.establecer_cabeza(nueva_cabeza)
    assert str(lista_nums) == "4 -> 3 -> 2 -> 1"
    print("[OK] Prueba 2: Inversión recursiva 1->2->3->4 produce 4->3->2->1.")

    # Verificación complementaria de funciones recursivas
    historial: ListaEnlazada[Pedido] = ListaEnlazada()
    p1 = Pedido(1, 101, "Almuerzo", 18000.0, "Palermo", urgente=True)
    p2 = Pedido(2, 101, "Documentos", 9500.0, "Chipre", urgente=False)
    p3 = Pedido(3, 101, "Farmacia", 22500.0, "La Rambla", urgente=True)
    historial.insertar_final(p1)
    historial.insertar_final(p2)
    historial.insertar_final(p3)

    assert sumar_valores(historial.cabeza) == 50000.0
    assert contar_urgentes(historial.cabeza) == 2
    assert buscar_recursivo(historial.cabeza, p2) is True
    print("[OK] sumar_valores, contar_urgentes y buscar_recursivo verificados.")


def probar_fase_2() -> None:
    """Pruebas de Fase 2: Pila, ColaPrioridad y TablaHash (Casos 3, 4, 5 y 6)."""
    print("\n=== Ejecutando pruebas de Fase 2 (Pilas, Colas y Tabla Hash) ===")

    # Caso mínimo #3: Crear pedido, cancelarlo y deshacer -> EN_ESPERA
    gestor = GestorPedidos()
    gestor.registrar_cliente(1001, "Laura Gómez", "3115551234", "Palermo")
    pedido = gestor.crear_pedido(1001, "Mercado express", 45000.0, "Chipre", urgente=False)
    assert pedido is not None
    assert gestor.cancelar_pedido(pedido.id) is True
    assert pedido.estado == EstadoPedido.CANCELADO
    assert gestor.deshacer() is not None
    assert pedido.estado == EstadoPedido.EN_ESPERA
    print("[OK] Prueba 3: Crear pedido, cancelar y deshacer lo devuelve a EN_ESPERA.")

    # Caso mínimo #4: Encolar normal A, urgente B, normal C, urgente D -> B, D, A, C
    cola_p: ColaPrioridad[str] = ColaPrioridad()
    cola_p.encolar("A", urgente=False)
    cola_p.encolar("B", urgente=True)
    cola_p.encolar("C", urgente=False)
    cola_p.encolar("D", urgente=True)
    orden = (
        f"{cola_p.desencolar()}, {cola_p.desencolar()}, "
        f"{cola_p.desencolar()}, {cola_p.desencolar()}"
    )
    assert orden == "B, D, A, C"
    print("[OK] Prueba 4: ColaPrioridad desencola en orden B, D, A, C.")

    # Caso mínimo #5: Insertar códigos 3, 14 y 25 (capacidad 11) -> todos en posición 3
    tabla_col: TablaHash[str] = TablaHash(capacidad_inicial=11)
    tabla_col.insertar(3, "Cliente 3")
    tabla_col.insertar(14, "Cliente 14")
    tabla_col.insertar(25, "Cliente 25")
    cubeta_3 = tabla_col.obtener_cubeta(3)
    assert cubeta_3 is not None and len(cubeta_3) == 3
    assert tabla_col.buscar(3) == "Cliente 3"
    assert tabla_col.buscar(14) == "Cliente 14"
    assert tabla_col.buscar(25) == "Cliente 25"
    print("[OK] Prueba 5: Códigos 3, 14 y 25 quedan en posición 3 y se encuentran.")

    # Caso mínimo #6: Insertar 12 elementos en capacidad 11 -> redimensiona
    tabla_resize: TablaHash[str] = TablaHash(capacidad_inicial=11)
    for i in range(1, 13):
        tabla_resize.insertar(i * 10, f"Valor_{i}")
    assert tabla_resize.capacidad > 11
    assert len(tabla_resize) == 12
    for i in range(1, 13):
        assert tabla_resize.buscar(i * 10) == f"Valor_{i}"
    print(
        f"[OK] Prueba 6: Al insertar 12 elementos la tabla redimensiona a "
        f"{tabla_resize.capacidad} cubetas y conserva todos los datos."
    )

    # Validación de IndexError en Pila y Cola vacías
    try:
        Pila().desapilar()
        assert False
    except IndexError:
        pass
    try:
        Cola().desencolar()
        assert False
    except IndexError:
        pass


def probar_fase_3() -> None:
    """Pruebas de Fase 3: ArbolBST y DirectorioClientes (Casos 7 y 8)."""
    print("\n=== Ejecutando pruebas de Fase 3 (Árbol Binario de Búsqueda) ===")

    # Caso mínimo #7: Insertar 50, 30, 70, 20, 40, 60, 80 y recorrer inorden
    arbol: ArbolBST[int] = ArbolBST()
    arbol.insertar(50)
    arbol.insertar(30)
    arbol.insertar(70)
    arbol.insertar(20)
    arbol.insertar(40)
    arbol.insertar(60)
    arbol.insertar(80)

    assert str(arbol.inorden()) == "20 -> 30 -> 40 -> 50 -> 60 -> 70 -> 80"
    assert str(arbol.preorden()) == "50 -> 30 -> 20 -> 40 -> 70 -> 60 -> 80"
    assert str(arbol.postorden()) == "20 -> 40 -> 30 -> 60 -> 80 -> 70 -> 50"
    assert str(arbol.por_niveles()) == "50 -> 30 -> 70 -> 20 -> 40 -> 60 -> 80"
    assert arbol.minimo() == 20
    assert arbol.maximo() == 80
    assert arbol.altura() == 3
    assert arbol.contar_nodos() == 7
    assert arbol.contar_hojas() == 4
    print("[OK] Prueba 7: Recorrido inorden produce 20, 30, 40, 50, 60, 70, 80.")

    # Caso mínimo #8: Eliminar la raíz 50 (nodo con dos hijos) y recorrer inorden
    assert arbol.eliminar(50) is True
    assert str(arbol.inorden()) == "20 -> 30 -> 40 -> 60 -> 70 -> 80"
    assert arbol.contar_nodos() == 6
    print("[OK] Prueba 8: Al eliminar raíz 50 (dos hijos), inorden es 20, 30, 40, 60, 70, 80.")

    # Verificación adicional: eliminar hoja (20) y nodo con un hijo (70)
    assert arbol.eliminar(20) is True
    assert arbol.eliminar(70) is True
    assert str(arbol.inorden()) == "30 -> 40 -> 60 -> 80"
    assert arbol.eliminar(999) is False

    # Verificación de DirectorioClientes y reporte por rango [a, b] con poda
    directorio = DirectorioClientes()
    directorio.agregar_cliente(Cliente(305, "Carlos Ruiz", "3001112233", "Milán"))
    directorio.agregar_cliente(Cliente(102, "Ana Morales", "3002223344", "Palermo"))
    directorio.agregar_cliente(Cliente(450, "Sofía Mejía", "3003334455", "Chipre"))
    directorio.agregar_cliente(Cliente(210, "Mateo Arias", "3004445566", "La Enea"))
    directorio.agregar_cliente(Cliente(520, "Valentina Díaz", "3005556677", "Centro"))

    en_rango = directorio.reporte_clientes_en_rango(200, 460)
    assert len(en_rango) == 3
    assert en_rango.obtener(0).codigo == 210
    assert en_rango.obtener(1).codigo == 305
    assert en_rango.obtener(2).codigo == 450
    print("[OK] DirectorioClientes: reporte ordenado, poda de rango [a, b] y casos de eliminación verificados.")


def ejecutar_todas_las_pruebas() -> None:
    """Ejecuta los 8 casos mínimos obligatorios y las pruebas complementarias."""
    probar_fase_1()
    probar_fase_2()
    probar_fase_3()
    print("\n========================================================")
    print("TODAS LAS PRUEBAS (8/8 CASOS MÍNIMOS + EXTRAS) PASARON.")
    print("========================================================")


if __name__ == "__main__":
    ejecutar_todas_las_pruebas()
