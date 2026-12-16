# DomiRuta Manizales — Sistema de Gestión de Domicilios

Proyecto final de la asignatura **Estructuras de Datos Aplicadas (`230G8F`)**, Departamento de Sistemas e Informática, Universidad de Caldas.

Sistema de consola desarrollado en **Python 3.10+** que implementa desde cero todas las estructuras de datos lineales y no lineales vistas en el curso (sin utilizar colecciones nativas del lenguaje como soporte) para gestionar clientes, pedidos, prioridades, deshacer operaciones y reportes ordenados de una empresa de domicilios en Manizales.

---

## Integrantes
* *(Agregar nombre completo — Integrante 1)*
* *(Agregar nombre completo — Integrante 2)*
* *(Agregar nombre completo — Integrante 3, si aplica)*

**Docente:** Julián David Buitrago Orozco

---

## Requisitos e Instalación
* **Python:** `3.10` o superior (sin librerías externas).

```bash
git clone <URL-DEL-REPOSITORIO>
cd domiruta
```

## Ejecución

Aplicación principal:

```bash
python main.py
```

Suite de pruebas automatizadas (8 casos mínimos + complementarios):

```bash
python pruebas.py
```

Experimento de rendimiento (10.000 clientes, `ListaEnlazada` vs. `TablaHash`):

```bash
python -m util.experimento
```

## Arquitectura del Proyecto

```text
domiruta/
├── docs/
│   └── diagrama_clases.md       # Diagrama de clases del sistema
├── estructuras/                 # Biblioteca propia genérica (sin dependencia del dominio)
│   ├── __init__.py
│   ├── nodo.py                  # Nodo enlazado genérico
│   ├── lista_enlazada.py        # ListaEnlazada simple (cabeza y cola)
│   ├── pila.py                  # Pila LIFO con nodos
│   ├── cola.py                  # Cola FIFO con nodos
│   ├── cola_prioridad.py        # ColaPrioridad (dos colas internas O(1))
│   ├── tabla_hash.py            # TablaHash con encadenamiento y resize primo
│   └── arbol_bst.py             # ArbolBST con 3 casos de eliminación, recorridos y poda
├── modelo/
│   ├── __init__.py
│   ├── cliente.py               # Cliente (comparable por código + historial ListaEnlazada)
│   ├── pedido.py                # Pedido y Enum EstadoPedido
│   └── operacion.py             # Operacion para pila de Deshacer
├── servicios/
│   ├── __init__.py
│   ├── gestor_pedidos.py        # Flujo de clientes, pedidos, cola de prioridad y deshacer
│   └── directorio_clientes.py   # Reportes ordenados y por rango [a, b] sobre ArbolBST
├── util/
│   ├── __init__.py
│   ├── recursion.py             # 4 funciones recursivas obligatorias sobre nodos
│   └── experimento.py           # Benchmark ListaEnlazada vs. TablaHash
├── ANALISIS.md                  # Resultados del experimento y análisis de recursión
├── README.md
├── main.py                      # Menú interactivo de consola
└── pruebas.py                   # Casos de prueba mínimos y validaciones
```

## Descripción del Menú Principal

1. **Registrar cliente:** guarda el cliente en `TablaHash` (búsqueda O(1)) y en `ArbolBST` (reportes ordenados).
2. **Buscar cliente por código:** consulta directa mediante `TablaHash`.
3. **Crear pedido:** agrega el pedido al historial del cliente (`ListaEnlazada`), a la `ColaPrioridad` y registra la acción en la `Pila`.
4. **Asignar siguiente pedido:** desencola priorizando pedidos urgentes y cambia su estado a `ASIGNADO`.
5. **Cancelar pedido:** cambia el estado a `CANCELADO`, lo retira de la cola si esperaba y apila la operación.
6. **Marcar pedido como ENTREGADO:** actualiza el estado y guarda respaldo en la pila.
7. **Ver cola de espera:** muestra pedidos pendientes en orden real de atención.
8. **Deshacer última operación:** revierte la cima de la `Pila` (crear, asignar, cancelar o cambiar estado).
9. **Ver historial y totales recursivos:** calcula valor total y pedidos urgentes usando `util/recursion.py`.
10. **Invertir historial:** invierte físicamente la lista enlazada del cliente mediante `invertir_lista`.
11. **Reporte de clientes ordenados:** recorrido inorden sobre `ArbolBST`.
12. **Reporte de clientes en rango [a, b]:** búsqueda en intervalo con poda de ramas.
13. **Diagnóstico del BST:** muestra nodos, hojas, altura, mínimo, máximo y los 4 recorridos (preorden, inorden, postorden y por niveles con `Cola`).
14. **Cargar datos de demostración:** precarga 6 clientes y 4 pedidos en Manizales.
15. **Ejecutar pruebas unitarias:** valida los 8 casos mínimos exigidos.
16. **Ejecutar experimento de rendimiento:** reproduce el benchmark de 10.000 clientes.

La numeración exacta puede variar; la lista completa aparece al ejecutar `python main.py`.

## Etiquetas de Entregables (Git Tags)
* `v1-listas`: Fase 1 — Nodo, `ListaEnlazada`, modelos y funciones recursivas.
* `v2-lineales`: Fase 2 — Pila, Cola, `ColaPrioridad`, `TablaHash`, `GestorPedidos` y experimento de rendimiento.
* `v3-arboles`: Fase 3 — `ArbolBST`, `DirectorioClientes`, pruebas completas y documentación final.