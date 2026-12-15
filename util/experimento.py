"""Experimento comparativo de rendimiento: ListaEnlazada vs. TablaHash."""

import random
import time
from typing import Optional

from estructuras.lista_enlazada import ListaEnlazada
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente


def _barrio_manizales(indice: int) -> str:
    """Retorna un barrio de Manizales según un índice sin usar listas ni tuplas."""
    mod = indice % 6
    if mod == 0:
        return "Palermo"
    if mod == 1:
        return "Chipre"
    if mod == 2:
        return "Milán"
    if mod == 3:
        return "La Enea"
    if mod == 4:
        return "San Jorge"
    return "Centro"


def _buscar_cliente_lineal(
    lista: ListaEnlazada[Cliente], codigo: int
) -> Optional[Cliente]:
    """Búsqueda secuencial O(n) de un cliente por código en ListaEnlazada."""
    actual = lista.cabeza
    while actual is not None:
        if actual.dato.codigo == codigo:
            return actual.dato
        actual = actual.siguiente
    return None


def ejecutar_experimento_rendimiento(
    total_clientes: int = 10000,
    total_busquedas: int = 1000,
    semilla: int = 42,
) -> None:
    """
    Carga 'total_clientes' clientes aleatorios en una ListaEnlazada y en una
    TablaHash, mide 'total_busquedas' búsquedas con time.perf_counter() e
    imprime la tabla comparativa lista para documentar en ANALISIS.md.
    """
    print("\n=== EXPERIMENTO DE RENDIMIENTO: LISTA ENLAZADA VS. TABLA HASH ===")
    print(f"Generando {total_clientes:,} clientes aleatorios (semilla={semilla})...")

    rng = random.Random(semilla)
    lista_clientes: ListaEnlazada[Cliente] = ListaEnlazada()
    tabla_clientes: TablaHash[Cliente] = TablaHash()
    codigos_a_buscar: ListaEnlazada[int] = ListaEnlazada()

    paso_muestra = max(1, total_clientes // total_busquedas)
    creados = 0
    muestreados = 0

    while creados < total_clientes:
        codigo = rng.randint(100000, 999999)
        if tabla_clientes.buscar(codigo) is not None:
            continue

        cliente = Cliente(
            codigo=codigo,
            nombre=f"Cliente_{creados + 1}",
            telefono=f"310{rng.randint(1000000, 9999999)}",
            barrio=_barrio_manizales(creados),
        )
        lista_clientes.insertar_final(cliente)
        tabla_clientes.insertar(codigo, cliente)

        # Seleccionamos 1.000 códigos repartidos uniformemente a lo largo de la lista
        if creados % paso_muestra == 0 and muestreados < total_busquedas:
            codigos_a_buscar.insertar_final(codigo)
            muestreados += 1

        creados += 1

    # 1. Medir 1.000 búsquedas en ListaEnlazada (O(n) por búsqueda)
    inicio_lista = time.perf_counter()
    encontrados_lista = 0
    actual = codigos_a_buscar.cabeza
    while actual is not None:
        if _buscar_cliente_lineal(lista_clientes, actual.dato) is not None:
            encontrados_lista += 1
        actual = actual.siguiente
    tiempo_lista = time.perf_counter() - inicio_lista

    # 2. Medir 1.000 búsquedas en TablaHash (O(1) promedio por búsqueda)
    inicio_hash = time.perf_counter()
    encontrados_hash = 0
    actual = codigos_a_buscar.cabeza
    while actual is not None:
        if tabla_clientes.buscar(actual.dato) is not None:
            encontrados_hash += 1
        actual = actual.siguiente
    tiempo_hash = time.perf_counter() - inicio_hash

    aceleracion = tiempo_lista / tiempo_hash if tiempo_hash > 0 else 0.0

    print("\nResultados obtenidos:")
    print("| Estructura       | Clientes | Búsquedas | Encontrados | Tiempo total (s) | Tiempo total (ms) |")
    print("|------------------|----------|-----------|-------------|------------------|-------------------|")
    print(
        f"| ListaEnlazada    | {total_clientes:<8} | {total_busquedas:<9} | "
        f"{encontrados_lista:<11} | {tiempo_lista:<16.6f} | {tiempo_lista * 1000:<17.3f} |"
    )
    print(
        f"| TablaHash        | {total_clientes:<8} | {total_busquedas:<9} | "
        f"{encontrados_hash:<11} | {tiempo_hash:<16.6f} | {tiempo_hash * 1000:<17.3f} |"
    )
    print(
        f"\nCapacidad final de TablaHash: {tabla_clientes.capacidad} cubetas "
        f"(factor de carga: {tabla_clientes.factor_carga():.4f})"
    )
    print(f"Aceleración (Speedup): TablaHash fue {aceleracion:,.1f}x más rápida que ListaEnlazada.")


if __name__ == "__main__":
    ejecutar_experimento_rendimiento()
