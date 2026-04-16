"""
====================================================
BÚSQUEDA EN ANCHURA (BFS - Breadth-First Search)
====================================================
Curso: Inteligencia Artificial
Docente: Juan Villegas Cubas
Tema: Estrategias de Búsqueda No Informada

DESCRIPCIÓN:
  Explora el árbol/grafo nivel por nivel usando una cola (FIFO).
  Garantiza encontrar el camino con MENOS PASOS cuando todos
  los costos de aristas son iguales.

PROPIEDADES:
  - Completo:  Sí (si la solución existe, la encuentra)
  - Óptimo:    Sí (cuando costos son uniformes)
  - Tiempo:    O(b^d)   donde b=factor de ramificación, d=profundidad
  - Espacio:   O(b^d)   ← mayor desventaja (guarda todos los nodos)
====================================================
"""

from collections import deque

# Grafo ejemplo 1, Diccionario de adyacencia {nodo: [vecinos]}
GRAFO = {
    'Lima': ['Ica', 'Huancayo', 'Huacho'],
    'Ica': ['Arequipa', 'Nazca'],
    'Huancayo': ['Ayacucho', 'Huánuco'],
    'Huacho': ['Lima'],
    'Arequipa': ['Cusco', 'Puno'],
    'Nazca': ['Ica'],
    'Ayacucho': ['Cusco'],
    'Huánuco': ['Lima'],
    'Cusco': ['Puno'],
    'Puno':[],
}

# ── Implementación BFS ────────────────────────────────────────────────────────
def bfs(grafo: dict, inicio: str, objetivo: str) -> list | None:

    visitados = set([inicio])
    cola = deque([(inicio, [inicio])])
    print(f"BFS: '{inicio}' → '{objetivo}'")
    print(f"Cola inicial: {[inicio]}")

    iteracion = 0
    while cola:
        nodo, camino = cola.popleft()
        iteracion += 1
        print(f"  Iteración {iteracion}")
        print(f"  Nodo seleccionado : {nodo}")
        print(f"  Nodos visitados   : {sorted(visitados)}")
        print(f"  Nodos vecinos     : {grafo[nodo]}")

        if nodo == objetivo:
            print(f"\n✓ Meta '{objetivo}' encontrada!")
            print(f"  Camino: {' → '.join(camino)}")
            print(f"  Longitud: {len(camino) - 1} pasos")
            return camino

        for vecino in grafo[nodo]:
            if vecino not in visitados:
                visitados.add(vecino)
                cola.append((vecino, camino + [vecino]))
                print(f"    Encolando: {vecino}")

        print()

    print("\n✗ No se encontró camino.")
    return None

# ── Ejecución principal ───────────────────────────────────────────────────────

if __name__ == '__main__':
    print("EJEMPLO 1")
    print("-" * 40)
    resultado = bfs(GRAFO, 'Lima', 'Cusco')