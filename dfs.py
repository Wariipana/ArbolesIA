"""
====================================================
BÚSQUEDA EN PROFUNDIDAD (DFS - Depth-First Search)
====================================================
Curso: Inteligencia Artificial
Docente: Juan Villegas Cubas
Tema: Estrategias de Búsqueda No Informada

DESCRIPCIÓN:
  Explora el árbol/grafo rama por rama usando una pila (LIFO).
  No garantiza el camino con menos pasos, pero usa mucha
  menos memoria que BFS.

PROPIEDADES:
  - Completo:  Sí (en grafos finitos sin ciclos infinitos)
  - Óptimo:    No (puede encontrar un camino más largo)
  - Tiempo:    O(b^m)   donde b=factor de ramificación, m=profundidad máxima
  - Espacio:   O(b*m)   ← ventaja sobre BFS (solo guarda el camino actual)
====================================================
"""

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

# ── Implementación DFS ────────────────────────────────────────────────────────
def dfs(grafo: dict, inicio: str, objetivo: str) -> list | None:

    visitados = set([inicio])
    pila = [(inicio, [inicio])]
    print(f"DFS: '{inicio}' → '{objetivo}'")
    print(f"Pila inicial: {[inicio]}")

    iteracion = 0
    while pila:
        nodo, camino = pila.pop()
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

        for vecino in reversed(grafo[nodo]):
            if vecino not in visitados:
                visitados.add(vecino)
                pila.append((vecino, camino + [vecino]))
                print(f"    Apilando: {vecino}")

        print()

    print("\n✗ No se encontró camino.")
    return None

# ── Ejecución principal ───────────────────────────────────────────────────────

if __name__ == '__main__':
    print("EJEMPLO 1")
    print("-" * 40)
    resultado = dfs(GRAFO, 'Lima', 'Cusco')
