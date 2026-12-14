"""Aplicación de consola DomiRuta Manizales — Entregable Fase 1 (v1-listas)."""

from typing import Optional

from estructuras.lista_enlazada import ListaEnlazada
from modelo.cliente import Cliente
from modelo.pedido import Pedido
from pruebas import ejecutar_todas_las_pruebas
from util.recursion import contar_urgentes, invertir_lista, sumar_valores


def buscar_cliente_en_lista(
    clientes: ListaEnlazada[Cliente], codigo: int
) -> Optional[Cliente]:
    """Busca linealmente un cliente por código en la lista enlazada temporal."""
    actual = clientes.cabeza
    while actual is not None:
        if actual.dato.codigo == codigo:
            return actual.dato
        actual = actual.siguiente
    return None


def leer_entero(mensaje: str) -> int:
    """Solicita un número entero válido al usuario."""
    while True:
        try:
            return int(input(mensaje).strip())
        except ValueError:
            print("Error: ingresa un número entero válido.")


def leer_flotante(mensaje: str) -> float:
    """Solicita un valor numérico positivo al usuario."""
    while True:
        try:
            valor = float(input(mensaje).strip())
            if valor < 0:
                print("Error: el valor no puede ser negativo.")
                continue
            return valor
        except ValueError:
            print("Error: ingresa un número válido.")


def menu_fase_1() -> None:
    """Ejecuta el menú interactivo de consola correspondiente a la Fase 1."""
    clientes: ListaEnlazada[Cliente] = ListaEnlazada()
    siguiente_id_pedido = 1

    while True:
        print("\n================ DOMIRUTA MANIZALES (FASE 1) ================")
        print("1. Registrar cliente")
        print("2. Crear pedido para un cliente")
        print("3. Ver historial de un cliente y totales recursivos")
        print("4. Invertir historial de un cliente (recursivo)")
        print("5. Listar todos los clientes registrados")
        print("6. Ejecutar pruebas de Fase 1")
        print("0. Salir")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            codigo = leer_entero("Código numérico del cliente: ")
            if buscar_cliente_en_lista(clientes, codigo) is not None:
                print(f"Ya existe un cliente con código {codigo}.")
                continue
            nombre = input("Nombre completo: ").strip()
            telefono = input("Teléfono: ").strip()
            barrio = input("Barrio en Manizales: ").strip()
            clientes.insertar_final(Cliente(codigo, nombre, telefono, barrio))
            print(f"Cliente {nombre} registrado correctamente.")

        elif opcion == "2":
            codigo = leer_entero("Código del cliente: ")
            cliente = buscar_cliente_en_lista(clientes, codigo)
            if cliente is None:
                print(f"No se encontró un cliente con código {codigo}.")
                continue
            descripcion = input("Descripción del domicilio: ").strip()
            valor = leer_flotante("Valor del pedido ($): ")
            barrio_destino = input("Barrio de destino: ").strip()
            urgente_str = input("¿Es urgente? (s/n): ").strip().lower()
            urgente = urgente_str == "s"

            pedido = Pedido(
                id_pedido=siguiente_id_pedido,
                codigo_cliente=codigo,
                descripcion=descripcion,
                valor=valor,
                barrio_destino=barrio_destino,
                urgente=urgente,
            )
            cliente.agregar_pedido(pedido)
            siguiente_id_pedido += 1
            print(f"Pedido #{pedido.id} agregado al historial de {cliente.nombre}.")

        elif opcion == "3":
            codigo = leer_entero("Código del cliente: ")
            cliente = buscar_cliente_en_lista(clientes, codigo)
            if cliente is None:
                print(f"No se encontró un cliente con código {codigo}.")
                continue

            print(f"\n--- Historial de {cliente.nombre} ({cliente.codigo}) ---")
            if cliente.historial.esta_vacia():
                print("Este cliente aún no tiene pedidos registrados.")
            else:
                actual = cliente.historial.cabeza
                while actual is not None:
                    print(f"  - {actual.dato}")
                    actual = actual.siguiente
                total = sumar_valores(cliente.historial.cabeza)
                urgentes = contar_urgentes(cliente.historial.cabeza)
                print(f"Total pedidos: {len(cliente.historial)}")
                print(f"Pedidos urgentes (recursivo): {urgentes}")
                print(f"Valor acumulado (recursivo): ${total:,.0f}")

        elif opcion == "4":
            codigo = leer_entero("Código del cliente cuyo historial deseas invertir: ")
            cliente = buscar_cliente_en_lista(clientes, codigo)
            if cliente is None:
                print(f"No se encontró un cliente con código {codigo}.")
                continue
            nueva_cabeza = invertir_lista(cliente.historial.cabeza)
            cliente.historial.establecer_cabeza(nueva_cabeza)
            print("Historial invertido físicamente mediante recursión.")

        elif opcion == "5":
            print("\n--- Clientes registrados ---")
            if clientes.esta_vacia():
                print("No hay clientes registrados.")
            else:
                actual = clientes.cabeza
                while actual is not None:
                    print(f"  * {actual.dato}")
                    actual = actual.siguiente

        elif opcion == "6":
            ejecutar_todas_las_pruebas()

        elif opcion == "0":
            print("Saliendo de DomiRuta Manizales...")
            break

        else:
            print("Opción inválida. Intenta nuevamente.")


if __name__ == "__main__":
    menu_fase_1()
