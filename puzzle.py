"""
8-Puzzle Solver - Árbol de Decisiones Completo
Muestra todos los caminos posibles desde el estado inicial hasta el objetivo.
"""

from collections import deque


GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)

MOVES = {
    0: [1, 3],
    1: [0, 2, 4],
    2: [1, 5],
    3: [0, 4, 6],
    4: [1, 3, 5, 7],
    5: [2, 4, 8],
    6: [3, 7],
    7: [4, 6, 8],
    8: [5, 7],
}


def get_neighbors(state):
    """Retorna todos los estados vecinos moviendo el espacio vacío."""
    neighbors = []
    zero_idx = state.index(0)
    for neighbor_idx in MOVES[zero_idx]:
        new_state = list(state)
        new_state[zero_idx], new_state[neighbor_idx] = new_state[neighbor_idx], new_state[zero_idx]
        neighbors.append(tuple(new_state))
    return neighbors


def format_state(state):
    """Formatea el estado como una cuadrícula 3x3."""
    rows = []
    for row in range(3):
        cells = []
        for col in range(3):
            val = state[row * 3 + col]
            cells.append(' ' if val == 0 else str(val))
        rows.append('|'.join(cells))
    return '\n'.join(rows)


def format_state_inline(state):
    """Formatea el estado en una sola línea."""
    return '[' + ' '.join(' ' if v == 0 else str(v) for v in state) + ']'


def build_decision_tree(initial_state, max_depth=None):
    """
    Construye el árbol de decisiones usando BFS.
    Retorna un dict: estado -> lista de (estado_hijo, profundidad)
    y también el dict de padres para reconstruir caminos.
    """
    if initial_state == GOAL_STATE:
        return {}, {initial_state: None}, 0

    # BFS con control de estados visitados para evitar ciclos
    # Nodo: (estado, profundidad, padre)
    tree = {}        # estado -> [estados_hijos]
    parent = {}      # estado -> estado_padre
    depth_map = {}   # estado -> profundidad

    queue = deque()
    queue.append((initial_state, 0))
    parent[initial_state] = None
    depth_map[initial_state] = 0

    found_depth = None

    while queue:
        state, depth = queue.popleft()

        if max_depth is not None and depth >= max_depth:
            continue

        if found_depth is not None and depth > found_depth:
            continue

        neighbors = get_neighbors(state)
        children = []

        for neighbor in neighbors:
            if neighbor in parent:
                continue  # evitar ciclos

            parent[neighbor] = state
            depth_map[neighbor] = depth + 1
            children.append(neighbor)
            queue.append((neighbor, depth + 1))

            if neighbor == GOAL_STATE:
                found_depth = depth + 1

        if children:
            tree[state] = children

    return tree, parent, depth_map


def get_path(parent, state):
    """Reconstruye el camino desde la raíz hasta el estado dado."""
    path = []
    current = state
    while current is not None:
        path.append(current)
        current = parent[current]
    path.reverse()
    return path


def print_tree(tree, parent, depth_map, initial_state, max_display_depth=None):
    """Imprime el árbol de decisiones en formato de árbol."""
    print("\n" + "=" * 60)
    print("ÁRBOL DE DECISIONES - 8-PUZZLE")
    print("=" * 60)

    total_nodes = len(depth_map)
    max_depth = max(depth_map.values()) if depth_map else 0
    goal_reached = GOAL_STATE in depth_map

    print(f"Estado inicial: {format_state_inline(initial_state)}")
    print(f"Estado objetivo: {format_state_inline(GOAL_STATE)}")
    print(f"Total de nodos explorados: {total_nodes}")
    print(f"Profundidad máxima explorada: {max_depth}")
    print(f"Solución encontrada: {'SÍ' if goal_reached else 'NO'}")
    if goal_reached:
        print(f"Profundidad de la solución: {depth_map[GOAL_STATE]}")
    print("=" * 60)

    # Imprimir árbol con indentación
    def print_node(state, prefix, is_last, depth):
        if max_display_depth is not None and depth > max_display_depth:
            return

        connector = "└── " if is_last else "├── "
        marker = " [META]" if state == GOAL_STATE else ""
        print(f"{prefix}{connector}{format_state_inline(state)}{marker}")

        children = tree.get(state, [])
        new_prefix = prefix + ("    " if is_last else "│   ")

        # Si se alcanza la profundidad límite de visualización y hay más hijos
        if max_display_depth is not None and depth == max_display_depth and children:
            print(f"{new_prefix}└── ... ({len(children)} hijo(s) no mostrado(s))")
            return

        for i, child in enumerate(children):
            is_last_child = (i == len(children) - 1)
            print_node(child, new_prefix, is_last_child, depth + 1)

    # Nodo raíz
    marker = " [META]" if initial_state == GOAL_STATE else ""
    print(f"{format_state_inline(initial_state)}{marker} (raíz)")

    children = tree.get(initial_state, [])
    for i, child in enumerate(children):
        is_last_child = (i == len(children) - 1)
        print_node(child, "", is_last_child, 1)


def print_solution_path(parent, depth_map):
    """Imprime el camino solución si existe."""
    if GOAL_STATE not in depth_map:
        print("\nNo se encontró solución en el espacio explorado.")
        return

    path = get_path(parent, GOAL_STATE)
    print(f"\n{'=' * 60}")
    print(f"CAMINO SOLUCIÓN ({len(path) - 1} movimientos)")
    print("=" * 60)

    for step, state in enumerate(path):
        label = "Inicio" if step == 0 else f"Paso {step}"
        if state == GOAL_STATE:
            label += " [META]"
        print(f"\n{label}:")
        print(format_state(state))
        if step < len(path) - 1:
            # Determinar qué pieza se movió
            next_state = path[step + 1]
            zero_pos = state.index(0)
            next_zero = next_state.index(0)
            moved_piece = state[next_zero]
            print(f"  -> Mover pieza {moved_piece}")


def print_all_paths_to_goal(tree, parent, depth_map, initial_state):
    """
    Muestra todos los caminos posibles desde el inicio hasta la meta,
    incluyendo caminos subóptimos dentro de la misma profundidad.
    """
    print(f"\n{'=' * 60}")
    print("TODOS LOS CAMINOS AL OBJETIVO")
    print("=" * 60)

    if GOAL_STATE not in depth_map:
        print("No se encontró la meta en el espacio explorado.")
        return

    # BFS para encontrar todos los caminos (sin restricción de ciclos estricta)
    # Usamos DFS con límite de profundidad para encontrar TODOS los caminos
    solution_depth = depth_map[GOAL_STATE]
    paths_found = []

    def dfs_all_paths(state, path, visited):
        if state == GOAL_STATE:
            paths_found.append(list(path))
            return
        if len(path) > solution_depth:
            return

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                visited.add(neighbor)
                path.append(neighbor)
                dfs_all_paths(neighbor, path, visited)
                path.pop()
                visited.remove(neighbor)

    dfs_all_paths(initial_state, [initial_state], {initial_state})

    print(f"Total de caminos óptimos encontrados: {len(paths_found)}")
    for i, path in enumerate(paths_found):
        print(f"\nCamino {i + 1} ({len(path) - 1} pasos):")
        for step, state in enumerate(path):
            label = f"  Paso {step}: {format_state_inline(state)}"
            if state == GOAL_STATE:
                label += " [META]"
            print(label)


def is_solvable(state):
    """
    Verifica si el puzzle es resoluble contando inversiones.
    Un puzzle es resoluble si el número de inversiones es par.
    """
    tiles = [x for x in state if x != 0]
    inversions = 0
    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if tiles[i] > tiles[j]:
                inversions += 1
    return inversions % 2 == 0


def get_initial_state():
    """Solicita al usuario el estado inicial del puzzle."""
    print("\n" + "=" * 60)
    print("  8-PUZZLE - ÁRBOL DE DECISIONES COMPLETO")
    print("=" * 60)
    print("\nEl puzzle es una cuadrícula 3x3 con piezas del 1 al 8 y un espacio vacío (0).")
    print(f"Estado objetivo: {format_state_inline(GOAL_STATE)}")
    print("\nIngresa los 9 valores separados por espacios (0 = espacio vacío).")
    print("Ejemplo: 1 2 3 4 5 6 7 0 8")
    print("         (fila 1: 1 2 3 | fila 2: 4 5 6 | fila 3: 7 _ 8)\n")

    while True:
        try:
            raw = input("Estado inicial > ").strip()
            values = list(map(int, raw.split()))

            if len(values) != 9:
                print("Error: debes ingresar exactamente 9 números.")
                continue

            if sorted(values) != list(range(9)):
                print("Error: debes usar exactamente los números del 0 al 8 sin repetir.")
                continue

            state = tuple(values)

            if not is_solvable(state):
                print("Este estado NO tiene solución (número de inversiones impar).")
                print("¿Deseas intentar con otro estado? (s/n): ", end="")
                resp = input().strip().lower()
                if resp != 's':
                    print("Saliendo...")
                    exit(0)
                continue

            return state

        except ValueError:
            print("Error: ingresa solo números enteros.")


def get_display_options():
    """Pregunta al usuario las opciones de visualización."""
    print("\n--- Opciones de visualización ---")
    print("1. Mostrar árbol completo (puede ser muy grande)")
    print("2. Mostrar árbol hasta cierta profundidad")
    print("3. Solo mostrar el camino solución")
    print("4. Mostrar árbol + camino solución + todos los caminos óptimos")

    while True:
        try:
            opt = int(input("Opción [1-4]: ").strip())
            if opt not in [1, 2, 3, 4]:
                print("Opción inválida.")
                continue
            break
        except ValueError:
            print("Ingresa un número.")

    max_depth = None
    max_display = None

    if opt == 2:
        while True:
            try:
                max_display = int(input("Profundidad máxima a mostrar: ").strip())
                if max_display < 1:
                    print("Ingresa un número mayor a 0.")
                    continue
                break
            except ValueError:
                print("Ingresa un número.")

    return opt, max_depth, max_display


def main():
    initial_state = get_initial_state()

    print(f"\nEstado inicial:\n{format_state(initial_state)}\n")

    opt, max_depth, max_display = get_display_options()

    print("\nConstruyendo árbol de decisiones...", end="", flush=True)
    tree, parent, depth_map = build_decision_tree(initial_state, max_depth)
    print(" listo.")

    if opt == 1:
        print_tree(tree, parent, depth_map, initial_state)
        print_solution_path(parent, depth_map)

    elif opt == 2:
        print_tree(tree, parent, depth_map, initial_state, max_display_depth=max_display)
        print_solution_path(parent, depth_map)

    elif opt == 3:
        print_solution_path(parent, depth_map)

    elif opt == 4:
        print_tree(tree, parent, depth_map, initial_state)
        print_solution_path(parent, depth_map)
        print_all_paths_to_goal(tree, parent, depth_map, initial_state)


if __name__ == "__main__":
    main()
