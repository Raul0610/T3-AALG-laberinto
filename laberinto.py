import time
import copy

# Definición del laberinto 9x9 según las reglas del problema
# 'I' = Inicio (equivalente a 1), 'F' = Fin (equivalente a 1)
# 0 = Pared, 1 = Camino normal, -1 = Pierde 1 vida, -2 = Pierde 2 vidas
LABERINTO_ORIGINAL = [
    ['F',  1,  0,  0,  0,  1,  1, -1,  1],
    [ 1,  0,  1,  1,  1,  1,  0,  0,  1],
    [ 1,  1,  1,  0,  0, -2,  1,  1,  1],
    [ 0,  0,  1,  0,  1,  0,  0,  1,  0],
    [ 1,  1,  1,  1, -1,  1,  1,  1,  1],
    [ 1,  0,  0,  0,  0,  0,  1,  0,  1],
    [-1,  1,  1,  1,  1,  1,  1,  0, -2],
    [ 1,  0,  0,  0,  0,  0,  0,  0,  1],
    ['I',  1, -1,  1,  1,  1, -2,  1,  1]
]

# Orden de movimientos solicitado: Abajo, Derecha, Arriba, Izquierda
MOVIMIENTOS = [
    (1, 0, "Abajo"),
    (0, 1, "Derecha"),
    (-1, 0, "Arriba"),
    (0, -1, "Izquierda")
]

def imprimir_matriz(matriz):
    """Imprime la matriz de forma legible."""
    for fila in matriz:
        print(" ".join(f"{str(celda):>3}" for celda in fila))
    print()

def resolver_laberinto():
    # Posiciones iniciales y finales fijas
    inicio_f, inicio_c = 8, 0  # Esquina inferior-izquierda
    fin_f, fin_c = 0, 0        # Esquina superior-izquierda
    
    # Clonamos la matriz para no alterar la original al mostrar pasos
    matriz_trabajo = copy.deepcopy(LABERINTO_ORIGINAL)
    
    # Matriz de solución para marcar el camino ('*')
    solucion = [["." for _ in range(9)] for _ in range(9)]
    
    print("--- LABERINTO ORIGINAL ---")
    imprimir_matriz(LABERINTO_ORIGINAL)
    print("Iniciando búsqueda de camino...\n")
    
    # Conjunto para evitar ciclos (celdas visitadas en la rama actual)
    visitados = set()
    
    # Iniciamos el backtracking con 3 vidas
    exito = backtracking(inicio_f, inicio_c, fin_f, fin_c, 3, matriz_trabajo, solucion, visitados, paso=1)
    
    print("--- RESULTADO FINAL ---")
    if exito:
        print("¡LOGRÓ LA SALIDA CON ÉXITO!")
        print("\nMatriz con el camino recorrido ('*'):")
        imprimir_matriz(solucion)
    else:
        print("NO LO LOGRÓ. No existe un camino viable que resguarde las vidas del ratón. ")

def backtracking(f, c, fin_f, fin_c, vidas, matriz, solucion, visitados, paso):
    # Verificar límites de la matriz
    if not (0 <= f < 9 and 0 <= c < 9):
        return False
        
    celda = matriz[f][c]
    
    # Si es pared (0) o ya fue visitada en este camino, no se puede pasar
    if celda == 0 or (f, c) in visitados:
        return False
    
    # Calcular impacto en las vidas
    vidas_restantes = vidas
    if celda == -1:
        vidas_restantes -= 1
    elif celda == -2:
        vidas_restantes -= 2
        
    # Si se queda sin vidas (0 o menos), el camino es inviable
    if vidas_restantes <= 0:
        return False

    # Marcar paso actual en la solución y visitados
    solucion[f][c] = '*'
    visitados.add((f, c))
    
    # Mostrar el avance paso a paso en la consola
    print(f"Paso {paso}: Ratón en ({f}, {c}) | Celda: {celda} | Vidas restantes: {vidas_restantes}")
    # Opcional: Descomenta la siguiente línea si quieres ver la matriz animarse despacio
    # time.sleep(0.1) 

    # Condición de parada: Llegamos al destino final 'F'
    if f == fin_f and c == fin_c:
        return True

    # Explorar en el orden estricto: Abajo, Derecha, Arriba, Izquierda
    for df, dc, direccion in MOVIMIENTOS:
        if backtracking(f + df, c + dc, fin_f, fin_c, vidas_restantes, matriz, solucion, visitados, paso + 1):
            return True

    # --- BACKTRACKING (Deshacer pasos si este camino falló) ---
    solucion[f][c] = '.'
    visitados.remove((f, c))
    return False

if __name__ == "__main__":
    resolver_laberinto()