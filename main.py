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

"""Aplicación de consola DomiRuta Manizales — Entregable Fase 2 (v2-lineales)."""

from modelo.pedido import EstadoPedido
from pruebas import ejecutar_todas_las_pruebas
from servicios.gestor_pedidos import GestorPedidos
from util.experimento import ejecutar_experimento_rendimiento
from util.recursion import contar_urgentes, invertir_lista, sumar_valores


def leer_entero(mensaje: str) -> int:
    """Solicita un número entero válido al usuario."""
    while True:
        try:
            return int(input(mensaje).strip())
        except ValueError:
            print("Error: ingresa un número entero válido.")


def leer_flotante(mensaje: str) -> float:
    """Solicita un valor numérico no negativo al usuario."""
    while True:
        try:
            valor = float(input(mensaje).strip())
            if valor < 0:
                print("Error: el valor no puede ser negativo.")
                continue
            return valor
        except ValueError:
            print("Error: ingresa un número válido.")


def menu_fase_2() -> None:
    """Ejecuta el menú interactivo de consola correspondiente a la Fase 2."""
    gestor = GestorPedidos()

    while True:
        print("\n================ DOMIRUTA MANIZALES (FASE 2) ================")
        print("1.  Registrar cliente")
        print("2.  Buscar cliente por código (Tabla Hash)")
        print("3.  Crear pedido")
        print("4.  Asignar siguiente pedido (Cola de Prioridad)")
        print("5.  Cancelar pedido")
        print("6.  Marcar pedido como ENTREGADO")
        print("7.  Ver cola de espera")
        print("8.  Deshacer última operación (Pila)")
        print("9.  Ver historial de cliente y totales recursivos")
        print("10. Invertir historial de cliente (recursivo)")
        print("11. Ejecutar pruebas unitarias (Fases 1 y 2)")
        print("12. Ejecutar experimento de rendimiento (10.000 clientes)")
        print("0.  Salir")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            codigo = leer_entero("Código numérico del cliente: ")
            nombre = input("Nombre completo: ").strip()
            telefono = input("Teléfono: ").strip()
            barrio = input("Barrio en Manizales: ").strip()
            cliente = gestor.registrar_cliente(codigo, nombre, telefono, barrio)
            if cliente is None:
                print(f"Ya existe un cliente registrado con el código {codigo}.")
            else:
                print(
                    f"Cliente {cliente.nombre} registrado en TablaHash "
                    f"(factor de carga: {gestor.tabla_clientes.factor_carga():.2f})."
                )

        elif opcion == "2":
            codigo = leer_entero("Código del cliente a buscar: ")
            cliente = gestor.buscar_cliente(codigo)
            if cliente is None:
                print(f"No existe ningún cliente con código {codigo}.")
            else:
                print(f"Cliente encontrado: {cliente}")

        elif opcion == "3":
            codigo = leer_entero("Código del cliente: ")
            if gestor.buscar_cliente(codigo) is None:
                print(f"No se encontró el cliente con código {codigo}. Regístralo primero.")
                continue
            descripcion = input("Descripción del domicilio: ").strip()
            valor = leer_flotante("Valor del pedido ($): ")
            barrio_destino = input("Barrio de destino: ").strip()
            urgente = input("¿Es urgente? (s/n): ").strip().lower() == "s"

            pedido = gestor.crear_pedido(codigo, descripcion, valor, barrio_destino, urgente)
            if pedido is not None:
                print(f"Pedido creado y encolado: {pedido}")

        elif opcion == "4":
            pedido = gestor.asignar_siguiente_pedido()
            if pedido is None:
                print("No hay pedidos en la cola de espera.")
            else:
                print(f"Pedido asignado a domiciliario: {pedido}")

        elif opcion == "5":
            id_pedido = leer_entero("ID del pedido a cancelar: ")
            if gestor.cancelar_pedido(id_pedido):
                print(f"Pedido #{id_pedido} cancelado correctamente.")
            else:
                print(
                    f"No se pudo cancelar el pedido #{id_pedido} "
                    "(no existe o ya estaba cancelado/entregado)."
                )

        elif opcion == "6":
            id_pedido = leer_entero("ID del pedido a marcar como ENTREGADO: ")
            if gestor.cambiar_estado_pedido(id_pedido, EstadoPedido.ENTREGADO):
                print(f"Pedido #{id_pedido} actualizado a ENTREGADO.")
            else:
                print(f"No se pudo actualizar el pedido #{id_pedido}.")

        elif opcion == "7":
            print(f"\n--- Cola de espera ({len(gestor.cola_espera)} pedidos) ---")
            if gestor.cola_espera.esta_vacia():
                print("La cola de espera está vacía.")
            else:
                posicion = 1
                for pedido in gestor.cola_espera:
                    print(f"  {posicion}. {pedido}")
                    posicion += 1

        elif opcion == "8":
            op = gestor.deshacer()
            if op is None:
                print("No hay operaciones en la pila para deshacer.")
            else:
                print(f"Operación revertida: {op.tipo} -> {op.dato_afectado}")

        elif opcion == "9":
            codigo = leer_entero("Código del cliente: ")
            cliente = gestor.buscar_cliente(codigo)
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

        elif opcion == "10":
            codigo = leer_entero("Código del cliente cuyo historial deseas invertir: ")
            cliente = gestor.buscar_cliente(codigo)
            if cliente is None:
                print(f"No se encontró un cliente con código {codigo}.")
                continue
            nueva_cabeza = invertir_lista(cliente.historial.cabeza)
            cliente.historial.establecer_cabeza(nueva_cabeza)
            print("Historial invertido físicamente mediante recursión.")

        elif opcion == "11":
            ejecutar_todas_las_pruebas()

        elif opcion == "12":
            ejecutar_experimento_rendimiento()

        elif opcion == "0":
            print("Saliendo de DomiRuta Manizales...")
            break

        else:
            print("Opción inválida. Intenta nuevamente.")


if __name__ == "__main__":
    menu_fase_2()
