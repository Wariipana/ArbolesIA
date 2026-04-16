"""
====================================================
BÚSQUEDA DE COSTO UNIFORME (UCS - Uniform Cost Search)
====================================================
Curso: Inteligencia Artificial
Docente: Juan Villegas Cubas
Tema: Estrategias de Búsqueda No Informada

DESCRIPCIÓN:
  Explora el grafo expandiendo siempre el nodo de menor
  costo acumulado usando una cola de prioridad (min-heap).
  Garantiza encontrar el camino de MENOR COSTO TOTAL.

PROPIEDADES:
  - Completo:  Sí (si los costos son positivos)
  - Óptimo:    Sí (encuentra el camino de menor costo)
  - Tiempo:    O(b^(1 + C*/ε))  donde C*=costo óptimo, ε=costo mínimo de arista
  - Espacio:   O(b^(1 + C*/ε)) ← guarda todos los nodos en la frontera
====================================================
"""

import heapq

# Grafo dirigido: { nodo: { vecino: costo } }
GRAFO = {
    "Lima": {
        "Ica": 303,
        "Huancayo": 298,
        "Huacho": 150
    },
    "Huacho": {},
    "Huancayo": {
        "Lima": 298,
        "Ayacucho": 257
    },
    "Ica": {
        "Nazca": 140,
        "Arequipa": 785
    },
    "Nazca": {
        "Arequipa": 566
    },
    "Ayacucho": {
        "Cusco": 510
    },
    "Arequipa": {
        "Puno": 297,
        "Cusco": 521
    },
    "Puno": {
        "Cusco": 388
    },
    "Cusco": {
        "Puno": 388
    }
}

# ── Implementación UCS ────────────────────────────────────────────────────────
def ucs(grafo: dict, inicio: str, objetivo: str) -> tuple[list, int] | None:

    visitados = set()
    # heap: (costo_acumulado, nodo, camino)
    heap = [(0, inicio, [inicio])]
    print(f"UCS: '{inicio}' → '{objetivo}'")
    print(f"Cola de prioridad inicial: [({inicio}, costo=0)]")

    iteracion = 0
    while heap:
        costo, nodo, camino = heapq.heappop(heap)
        iteracion += 1

        print(f"\n  Iteración {iteracion}")
        print(f"  Nodo seleccionado : {nodo} (costo acumulado: {costo})")
        print(f"  Nodos visitados   : {sorted(visitados) if visitados else '[]'}")
        print(f"  Nodos vecinos     : {grafo[nodo]}")

        if nodo in visitados:
            print(f"    (ya visitado, se omite)")
            continue

        visitados.add(nodo)

        if nodo == objetivo:
            print(f"\n✓ Meta '{objetivo}' encontrada!")
            print(f"  Camino: {' → '.join(camino)}")
            print(f"  Costo total: {costo} km")
            return camino, costo

        for vecino, peso in grafo[nodo].items():
            if vecino not in visitados:
                nuevo_costo = costo + peso
                heapq.heappush(heap, (nuevo_costo, vecino, camino + [vecino]))
                print(f"    Encolando: {vecino} (costo acumulado: {nuevo_costo})")

    print("\n✗ No se encontró camino.")
    return None

# ── Ejecución principal ───────────────────────────────────────────────────────

if __name__ == '__main__':
    print("EJEMPLO 1")
    print("-" * 40)
    resultado = ucs(GRAFO, 'Lima', 'Cusco')
