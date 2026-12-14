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
