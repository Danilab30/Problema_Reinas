import random
import time

def calculate_heuristic(board, n):
    """Calcula el número de pares de reinas que se atacan."""
    attacks = 0
    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j]:
                attacks += 1
            if abs(board[i] - board[j]) == abs(i - j):
                attacks += 1
    return attacks

def get_best_neighbor(board, n):
    """Encuentra el mejor estado vecino (moviendo una reina)."""
    best_board = list(board)
    current_heuristic = calculate_heuristic(board, n)
    best_heuristic = current_heuristic
    
    for col_to_move in range(n):
        original_row = board[col_to_move]
        for row_to_move in range(n):
            if row_to_move == original_row:
                continue
            
            board[col_to_move] = row_to_move
            new_heuristic = calculate_heuristic(board, n)
            
            if new_heuristic < best_heuristic:
                best_heuristic = new_heuristic
                best_board = list(board)
        
        board[col_to_move] = original_row
        
    return best_board, best_heuristic

def find_hill_climbing_solution(n):
    """
    Función principal para resolver N-Reinas con Hill Climbing.
    Añade medición de tiempo y contadores.
    """
    stats = {
        'n': n,
        'algoritmo': 'Hill Climbing',
        'tiempo_ejecucion_s': 0,
        'iteraciones': 0,
        'encontro_solucion': False,
        'minimo_local': False,
        'heuristica_final': -1,
        'solucion': None
    }

    start_time = time.perf_counter()

    current_board = [random.randint(0, n - 1) for _ in range(n)]
    current_heuristic = calculate_heuristic(current_board, n)
    
    while current_heuristic > 0:
        neighbor_board, neighbor_heuristic = get_best_neighbor(current_board, n)
        
        if neighbor_heuristic >= current_heuristic:
            stats['minimo_local'] = True
            break 
        
        stats['iteraciones'] += 1
        current_board = neighbor_board
        current_heuristic = neighbor_heuristic
    
    end_time = time.perf_counter()
    stats['tiempo_ejecucion_s'] = end_time - start_time
    stats['heuristica_final'] = current_heuristic

    if current_heuristic == 0:
        stats['encontro_solucion'] = True
        stats['solucion'] = current_board
    
    print(f"--- Hill Climbing (N={n}) ---")
    print(f"Solución encontrada: {stats['encontro_solucion']}")
    print(f"Atascado en mínimo local: {stats['minimo_local']}")
    print(f"Tiempo: {stats['tiempo_ejecucion_s']:.6f} s")
    print(f"Iteraciones (movimientos): {stats['iteraciones']}")
    
    return stats

# --- [NUEVA FUNCIÓN AÑADIDA PARA EXPERIMENTO 3] ---

def find_hill_climbing_restart_solution(n, max_restarts=100):
    """
    Función principal de Hill Climbing CON RANDOM-RESTART.
    [MODIFICACIÓN] Intenta resolver el problema, y si se atasca,
    reinicia con un nuevo tablero aleatorio hasta 'max_restarts' veces.
    """
    
    # [MODIFICACIÓN] Diccionario de estadísticas para la versión "Restart"
    stats = {
        'n': n,
        'algoritmo': 'Hill Climbing (Restart)',
        'tiempo_ejecucion_s': 0,
        'iteraciones_totales': 0, # Suma de todas las iteraciones
        'restarts': 0,
        'encontro_solucion': False,
        'minimo_local': False, # Se reportará True solo si se rinde
        'heuristica_final': -1,
        'solucion': None
    }

    start_time = time.perf_counter()

    # [MODIFICACIÓN] Bucle de reinicios aleatorios
    for i in range(max_restarts):
        stats['restarts'] = i
        
        # 1. Generar un nuevo estado inicial aleatorio
        current_board = [random.randint(0, n - 1) for _ in range(n)]
        current_heuristic = calculate_heuristic(current_board, n)
        
        # 2. Ejecutar el bucle de Hill Climbing (el original)
        while current_heuristic > 0:
            neighbor_board, neighbor_heuristic = get_best_neighbor(current_board, n)
            
            if neighbor_heuristic >= current_heuristic:
                # Atascado en mínimo local, romper este intento
                break 
            
            # Mover al mejor vecino
            stats['iteraciones_totales'] += 1
            current_board = neighbor_board
            current_heuristic = neighbor_heuristic
        
        # 3. Comprobar si encontramos la solución
        if current_heuristic == 0:
            stats['encontro_solucion'] = True
            stats['solucion'] = current_board
            break # ¡Éxito! Romper el bucle de reinicios
    
    # Si salimos del bucle (ya sea por éxito o por agotar reinicios)
    end_time = time.perf_counter()
    stats['tiempo_ejecucion_s'] = end_time - start_time
    stats['heuristica_final'] = current_heuristic

    # Si NO encontró solución después de todos los reinicios
    if not stats['encontro_solucion']:
        stats['minimo_local'] = True # Nos rendimos en un mínimo local

    # Imprimir resumen
    print(f"--- Hill Climbing RESTART (N={n}) ---")
    print(f"Solución encontrada: {stats['encontro_solucion']}")
    print(f"Reinicios realizados: {stats['restarts']}")
    print(f"Tiempo: {stats['tiempo_ejecucion_s']:.6f} s")
    print(f"Iteraciones totales: {stats['iteraciones_totales']}")
    
    return stats