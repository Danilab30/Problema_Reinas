import tracemalloc
import pandas as pd

# Importar las funciones de los otros archivos
from backtracking import find_backtracking_solution
from hill_climbing import find_hill_climbing_solution
from hill_climbing import find_hill_climbing_restart_solution


def correr_experimento_1():
    """
    Ejecuta el Experimento 1: Escalabilidad.
    Prueba N = 4, 8, 12, 16, 20 y mide tiempo y memoria.
    """
    
    print("Iniciando Experimento 1: Escalabilidad...")
    
    N_VALORES = [4, 8, 12, 16, 20]
    all_stats = []
    
    tracemalloc.start()
    
    for n in N_VALORES:
        print(f"\n--- Probando N = {n} ---")
        
        # --- Prueba 1: Backtracking ---
        tracemalloc.clear_traces()
        stats_bt = find_backtracking_solution(n)
        mem_current_bt, mem_peak_bt = tracemalloc.get_traced_memory()
        stats_bt['memoria_peak_bytes'] = mem_peak_bt
        all_stats.append(stats_bt)
        
        # --- Prueba 2: Hill Climbing ---
        tracemalloc.clear_traces()
        stats_hc = find_hill_climbing_solution(n)
        mem_current_hc, mem_peak_hc = tracemac.get_traced_memory()
        stats_hc['memoria_peak_bytes'] = mem_peak_hc
        all_stats.append(stats_hc)

    tracemalloc.stop()
    
    print("\n\n--- Resultados Finales del Experimento 1 ---")
    
    df = pd.DataFrame(all_stats)
    
    columnas_ordenadas = [
        'n',
        'algoritmo',
        'tiempo_ejecucion_s',
        'memoria_peak_bytes',
        'encontro_solucion',
        'minimo_local',
        'estados_explorados',
        'iteraciones',
        'heuristica_final'
    ]
    
    columnas_existentes = [col for col in columnas_ordenadas if col in df.columns]
    df_ordenado = df[columnas_existentes]
    
    print(df_ordenado.to_string())
    
    df_ordenado.to_csv("resultados_experimento_1.csv", index=False)
    print("\nResultados guardados en 'resultados_experimento_1.csv'")


def correr_experimento_2():
    """
    Ejecuta el Experimento 2: Consistencia de resultados.
    Prueba N = 8, 10 veces para cada algoritmo.
    """
    
    print("\n\nIniciando Experimento 2: Consistencia (N=8, 10 ejecuciones)...")
    
    N_FIJO = 8
    EJECUCIONES = 10
    all_stats_exp2 = []
    
    for i in range(EJECUCIONES):
        print(f"\n--- Ejecución {i+1} / {EJECUCIONES} (N={N_FIJO}) ---")
        
        # --- Prueba 1: Backtracking ---
        stats_bt = find_backtracking_solution(N_FIJO)
        stats_bt['ejecucion'] = i + 1
        all_stats_exp2.append(stats_bt)
        
        # --- Prueba 2: Hill Climbing ---
        stats_hc = find_hill_climbing_solution(N_FIJO)
        stats_hc['ejecucion'] = i + 1
        all_stats_exp2.append(stats_hc)

    print("\n\n--- Resultados Finales del Experimento 2 ---")
    
    df = pd.DataFrame(all_stats_exp2)
    
    columnas_ordenadas = [
        'ejecucion',
        'n',
        'algoritmo',
        'tiempo_ejecucion_s',
        'encontro_solucion',
        'minimo_local',
        'estados_explorados',
        'iteraciones',
        'heuristica_final',
        'solucion'
    ]
    
    columnas_existentes = [col for col in columnas_ordenadas if col in df.columns]
    df_ordenado = df[columnas_existentes]
    
    if 'solucion' in df_ordenado:
        df_ordenado['solucion'] = df_ordenado['solucion'].apply(lambda x: str(x) if x is not None else None)
    
    print(df_ordenado.to_string())
    
    df_ordenado.to_csv("resultados_experimento_2.csv", index=False)
    print("\nResultados guardados en 'resultados_experimento_2.csv'")


def correr_experimento_3():
    """
    Ejecuta el Experimento 3: Optimización y modificaciones.
    Compara Hill Climbing (Original) vs. Hill Climbing (Random-Restart)
    """
    
    print("\n\nIniciando Experimento 3: Comparación de Optimización...")
    
    N_VALORES_EXP3 = [12, 16] 
    EJECUCIONES_EXP3 = 5
    all_stats_exp3 = []
    
    for n in N_VALORES_EXP3:
        print(f"\n--- Probando N = {n} (5 veces) ---")
        for i in range(EJECUCIONES_EXP3):
            print(f"  Ejecución {i+1}/{EJECUCIONES_EXP3} (N={n})")
            
            # --- Prueba 1: Hill Climbing Original ---
            stats_hc_orig = find_hill_climbing_solution(n)
            stats_hc_orig['ejecucion'] = i + 1
            all_stats_exp3.append(stats_hc_orig)
            
            # --- Prueba 2: Hill Climbing con Restart ---
            stats_hc_restart = find_hill_climbing_restart_solution(n, max_restarts=200)
            stats_hc_restart['ejecucion'] = i + 1
            all_stats_exp3.append(stats_hc_restart)

    print("\n\n--- Resultados Finales del Experimento 3 ---")
    
    df = pd.DataFrame(all_stats_exp3)
    
    columnas_ordenadas = [
        'ejecucion',
        'n',
        'algoritmo',
        'tiempo_ejecucion_s',
        'encontro_solucion',
        'minimo_local',
        'iteraciones', 
        'iteraciones_totales', 
        'restarts', 
        'heuristica_final'
    ]
    
    columnas_existentes = [col for col in columnas_ordenadas if col in df.columns]
    df_ordenado = df[columnas_existentes]
    
    print(df_ordenado.to_string())
    
    df_ordenado.to_csv("resultados_experimento_3.csv", index=False)
    print("\nResultados guardados en 'resultados_experimento_3.csv'")


# --- [BLOQUE MODIFICADO CON MENÚ] ---
if __name__ == "__main__":
    
    while True:
        print("\n--- MENÚ DE EXPERIMENTOS N-REINAS ---")
        print("1. Experimento 1: Escalabilidad (N=4, 8, 12, 16, 20)")
        print("2. Experimento 2: Consistencia (N=8, 10 veces)")
        print("3. Experimento 3: Optimización (Comparar HC vs HC-Restart)")
        print("4. Salir")
        
        opcion = input("Elige una opción (1-4): ")
        
        if opcion == '1':
            correr_experimento_1()
        elif opcion == '2':
            correr_experimento_2()
        elif opcion == '3':
            correr_experimento_3()
        elif opcion == '4':
            print("Saliendo...")
            break
        else:
            print("Opción no válida. Por favor, intenta de nuevo.")