import time

def is_safe(board, row, col, n):
    """Verifica si es seguro poner una reina en board[row][col]"""
    for i in range(col):
        if board[row][i] == 1:
            return False
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False
    for i, j in zip(range(row, n, 1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False
    return True

def solve_n_queens_util(board, col, n, stats):
    """Función recursiva de backtracking"""
    stats['estados_explorados'] += 1

    if col >= n:
        stats['encontro_solucion'] = True
        return True
    
    for i in range(n):
        if is_safe(board, i, col, n):
            board[i][col] = 1
            
            if solve_n_queens_util(board, col + 1, n, stats):
                return True
            
            board[i][col] = 0 
            
    return False

def find_backtracking_solution(n):
    """
    Función principal para resolver N-Reinas con Backtracking.
    Añade medición de tiempo y contadores.
    """
    board = [[0 for _ in range(n)] for _ in range(n)]
    
    stats = {
        'n': n,
        'algoritmo': 'Backtracking',
        'tiempo_ejecucion_s': 0,
        'estados_explorados': 0,
        'encontro_solucion': False,
        'solucion': None
    }
    
    start_time = time.perf_counter()
    
    if solve_n_queens_util(board, 0, n, stats):
        stats['solucion'] = board 
    
    end_time = time.perf_counter()
    stats['tiempo_ejecucion_s'] = end_time - start_time
    
    print(f"--- Backtracking (N={n}) ---")
    print(f"Solución encontrada: {stats['encontro_solucion']}")
    print(f"Tiempo: {stats['tiempo_ejecucion_s']:.6f} s")
    print(f"Nodos explorados: {stats['estados_explorados']}")
    
    return stats