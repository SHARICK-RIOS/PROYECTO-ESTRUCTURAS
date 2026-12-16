# Análisis Técnico y Experimental — DomiRuta Manizales

## 1. Experimento de Rendimiento: `ListaEnlazada` vs. `TablaHash`

### Configuración del experimento
* **Dataset:** 10.000 clientes generados aleatoriamente con códigos únicos de 6 dígitos (`semilla = 42`).
* **Operación medida:** 1.000 búsquedas de clientes distribuidos uniformemente a lo largo del conjunto.
* **Instrumentación:** `time.perf_counter()` ejecutado mediante `python -m util.experimento`.
* **Configuración de `TablaHash`:** capacidad inicial `11`, función hash `codigo % capacidad`, manejo de colisiones por encadenamiento usando `ListaEnlazada` y redimensionamiento al siguiente número primo cuando el factor de carga supera `0.75`.

### Resultados obtenidos

| Estructura | Clientes | Búsquedas | Encontrados | Tiempo total (s) | Tiempo total (ms) | Complejidad teórica por búsqueda |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `ListaEnlazada` | 10.000 | 1.000 | 1.000 | `0.650584` | `650.584` | $O(n)$ |
| `TablaHash` | 10.000 | 1.000 | 1.000 | `0.001143` | `1.143` | $O(1)$ promedio |

* **Capacidad final de `TablaHash`:** `25.717` cubetas (tras redimensionamientos sucesivos por números primos).
* **Factor de carga final ($\alpha = n / m$):** `0.3888` ($\approx 0.39$ elementos por cubeta).
* **Aceleración observada (*Speedup*):** la `TablaHash` fue **569.2x más rápida** que la `ListaEnlazada`.

### Interpretación de los resultados
1. **Diferencia asintótica real:** en la `ListaEnlazada`, cada consulta debe recorrer en promedio $n/2 = 5.000$ nodos antes de localizar el código buscado, por lo que 1.000 búsquedas implican cerca de **5 millones de comparaciones**. En contraste, la `TablaHash` calcula `codigo % 25717` en tiempo constante y accede directamente a la cubeta correspondiente.
2. **Impacto del redimensionamiento primo y el umbral `0.75`:** mantener el factor de carga por debajo de `0.75` (quedando en `0.3888` después de la última expansión a `25.717`) asegura que casi todas las cubetas contengan 0 o 1 nodo, evitando que el encadenamiento se degrade a búsquedas lineales largas. El uso de capacidades primas reduce los patrones de colisión cuando las llaves siguen regularidades numéricas.
3. **Compromiso espacio vs. tiempo (*trade-off*):** la `TablaHash` sacrifica memoria adicional al mantener un arreglo de `25.717` posiciones (más del doble de los 10.000 clientes) a cambio de reducir el tiempo de respuesta en más de dos órdenes de magnitud. Para la operación en tiempo real de DomiRuta, donde los operadores consultan clientes continuamente, este intercambio es completamente favorable.

---

## 2. Justificación de Diseño de `ColaPrioridad`

Para `ColaPrioridad` se evaluaron dos alternativas: mantener una lista enlazada ordenada o utilizar **dos instancias internas de `Cola`** (`_cola_urgentes` y `_cola_normales`).

Se eligió la implementación con **dos colas internas** porque:
* **Eficiencia óptima:** tanto `encolar()` como `desencolar()` se ejecutan en tiempo constante **$O(1)$**, ya que solo insertan al final o retiran del frente de la cola correspondiente. Una lista enlazada ordenada requeriría recorrer los nodos urgentes en **$O(n)$** al insertar un nuevo pedido urgente o al ubicar la frontera de prioridades.
* **Orden FIFO garantizado:** al separar físicamente las dos prioridades en colas independientes, los pedidos urgentes siempre se atienden antes que los normales y se respeta estrictamente el orden de llegada dentro de cada grupo.
* **Reutilización directa:** aprovecha la clase `Cola` ya implementada y probada, sin duplicar lógica de punteros.

---

## 3. Límite de Recursión en Python (`sys.getrecursionlimit()`)

En el módulo `util/recursion.py`, las cuatro funciones obligatorias (`sumar_valores`, `contar_urgentes`, `buscar_recursivo` e `invertir_lista`) recorren la `ListaEnlazada` mediante llamadas recursivas:

* **Límite por defecto:** Python establece un tope máximo de profundidad de pila de llamadas cercano a **1.000 marcos** (consultable mediante `sys.getrecursionlimit()`). Este límite protege al intérprete contra desbordamientos de pila (*stack overflow*) a nivel de C.
* **Implicación práctica en DomiRuta:** como cada nodo de la lista genera un nuevo marco en la pila de ejecución, si el historial de un cliente frecuente supera aproximadamente los **990–1.000 pedidos**, invocar cualquiera de las funciones recursivas lanzará una excepción `RecursionError: maximum recursion depth exceeded`.
* **Ausencia de optimización de recursión de cola (TCO):** aunque `buscar_recursivo` está escrita con **recursión de cola** (la llamada recursiva es su última instrucción), el intérprete estándar CPython **no implementa *Tail Call Optimization***. Por tanto, consume $O(n)$ en memoria de pila igual que las funciones de recursión lineal (`sumar_valores`, `contar_urgentes` e `invertir_lista`).
* **Mitigación recomendada en producción:** para historiales de miles de pedidos, o bien se reemplaza el recorrido por una versión iterativa (que consume $O(1)$ de pila) o se gestiona cuidadosamente el tamaño máximo del historial antes de acudir a `sys.setrecursionlimit()`, ya que elevar ese límite arbitrariamente puede provocar el cierre abrupto del proceso por agotamiento de la pila del sistema operativo.