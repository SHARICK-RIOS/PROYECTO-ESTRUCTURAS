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


"""Aplicación de consola DomiRuta Manizales — Versión Final Integrada (v3-arboles)."""

from estructuras.lista_enlazada import ListaEnlazada
from modelo.cliente import Cliente
from modelo.pedido import EstadoPedido
from pruebas import ejecutar_todas_las_pruebas
from servicios.directorio_clientes import DirectorioClientes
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


def imprimir_lista_clientes(lista: ListaEnlazada[Cliente], titulo: str) -> None:
    """Imprime en consola los clientes contenidos en una ListaEnlazada."""
    print(f"\n--- {titulo} ({len(lista)} registros) ---")
    if lista.esta_vacia():
        print("No se encontraron clientes para este reporte.")
        return
    actual = lista.cabeza
    while actual is not None:
        print(f"  * {actual.dato}")
        actual = actual.siguiente


def cargar_datos_demo(gestor: GestorPedidos, directorio: DirectorioClientes) -> None:
    """Precarga clientes y pedidos de ejemplo en Manizales sin usar colecciones nativas."""
    c1 = gestor.registrar_cliente(500, "Laura Restrepo", "3104567890", "Palermo")
    if c1 is not None:
        directorio.agregar_cliente(c1)
    c2 = gestor.registrar_cliente(200, "Andrés Ocampo", "3119876543", "Chipre")
    if c2 is not None:
        directorio.agregar_cliente(c2)
    c3 = gestor.registrar_cliente(750, "Camila Giraldo", "3126549871", "Milán")
    if c3 is not None:
        directorio.agregar_cliente(c3)
    c4 = gestor.registrar_cliente(150, "Mateo Cardona", "3153214567", "La Enea")
    if c4 is not None:
        directorio.agregar_cliente(c4)
    c5 = gestor.registrar_cliente(350, "Sofía Arango", "3187412589", "San Jorge")
    if c5 is not None:
        directorio.agregar_cliente(c5)
    c6 = gestor.registrar_cliente(620, "Julián Marín", "3208529631", "Centro")
    if c6 is not None:
        directorio.agregar_cliente(c6)

    gestor.crear_pedido(500, "Almuerzo ejecutivo", 22000.0, "Palermo", urgente=False)
    gestor.crear_pedido(200, "Medicamentos urgentes", 38500.0, "Chipre", urgente=True)
    gestor.crear_pedido(750, "Documentos notaría", 12000.0, "Centro", urgente=False)
    gestor.crear_pedido(500, "Café y pastelería", 19000.0, "Milán", urgente=True)
    print("Datos de demostración cargados correctamente (6 clientes y 4 pedidos).")


def menu_principal() -> None:
    """Ejecuta el menú principal integrado con las 3 fases de DomiRuta."""
    gestor = GestorPedidos()
    directorio = DirectorioClientes()

    while True:
        print("\n================ DOMIRUTA MANIZALES (SISTEMA COMPLETO) ================")
        print("--- Gestión de Clientes y Pedidos ---")
        print("1.  Registrar cliente (Tabla Hash + Árbol BST)")
        print("2.  Buscar cliente por código (Tabla Hash O(1))")
        print("3.  Crear pedido")
        print("4.  Asignar siguiente pedido (Cola de Prioridad)")
        print("5.  Cancelar pedido")
        print("6.  Marcar pedido como ENTREGADO")
        print("7.  Ver cola de espera")
        print("8.  Deshacer última operación (Pila LIFO)")
        print("9.  Ver historial de cliente y totales recursivos")
        print("10. Invertir historial de cliente (recursivo)")
        print("--- Reportes y Recorridos del Árbol BST ---")
        print("11. Reporte: Clientes ordenados por código (InOrden)")
        print("12. Reporte: Clientes en un rango de códigos [a, b] (con poda)")
        print("13. Diagnóstico y recorridos del BST (Pre, In, Post, Niveles)")
        print("--- Utilidades, Pruebas y Benchmark ---")
        print("14. Cargar datos de demostración")
        print("15. Ejecutar pruebas unitarias (8 casos mínimos)")
        print("16. Ejecutar experimento de rendimiento (10.000 clientes)")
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
                directorio.agregar_cliente(cliente)
                print(
                    f"Cliente {cliente.nombre} registrado en TablaHash y ArbolBST "
                    f"(factor de carga hash: {gestor.tabla_clientes.factor_carga():.2f})."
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
            ordenados = directorio.reporte_clientes_ordenados()
            imprimir_lista_clientes(ordenados, "Clientes ordenados por código (InOrden)")

        elif opcion == "12":
            cod_min = leer_entero("Código mínimo del rango (a): ")
            cod_max = leer_entero("Código máximo del rango (b): ")
            if cod_min > cod_max:
                print("Error: el código mínimo no puede ser mayor que el máximo.")
                continue
            en_rango = directorio.reporte_clientes_en_rango(cod_min, cod_max)
            imprimir_lista_clientes(
                en_rango, f"Clientes en el rango [{cod_min}, {cod_max}] (con poda)"
            )

        elif opcion == "13":
            arbol = directorio.arbol
            print("\n--- Diagnóstico y Recorridos del ArbolBST ---")
            print(f"Total de nodos: {arbol.contar_nodos()}")
            print(f"Total de hojas: {arbol.contar_hojas()}")
            print(f"Altura del árbol: {arbol.altura()}")
            print(f"Código mínimo: {directorio.cliente_codigo_minimo()}")
            print(f"Código máximo: {directorio.cliente_codigo_maximo()}")

            if not arbol.esta_vacio():
                imprimir_codigos("PreOrden", arbol.preorden())
                imprimir_codigos("InOrden", arbol.inorden())
                imprimir_codigos("PostOrden", arbol.postorden())
                imprimir_codigos("Por niveles (Cola)", arbol.por_niveles())

        elif opcion == "14":
            cargar_datos_demo(gestor, directorio)

        elif opcion == "15":
            ejecutar_todas_las_pruebas()

        elif opcion == "16":
            ejecutar_experimento_rendimiento()

        elif opcion == "0":
            print("Saliendo de DomiRuta Manizales...")
            break

        else:
            print("Opción inválida. Intenta nuevamente.")


def imprimir_codigos(etiqueta: str, lista: ListaEnlazada[Cliente]) -> None:
    """Imprime únicamente la secuencia de códigos de un recorrido."""
    secuencia = ""
    actual = lista.cabeza
    while actual is not None:
        secuencia += str(actual.dato.codigo)
        if actual.siguiente is not None:
            secuencia += " -> "
        actual = actual.siguiente
    print(f"  {etiqueta:<20}: {secuencia}")


if __name__ == "__main__":
    menu_principal()
