import random
def crear_matriz(n):
    matriz = []
    for i in range(n):
        fila = []
        for j in range(n):
            fila.append(random.randint(99, 999))
        matriz.append(fila)
    return matriz

def mostrar_matriz(matriz):
    print("\nMATRIZ GENERADA:\n")
    for fila in matriz:
        for elemento in fila:
            print(f"{elemento:4}", end=" ")
        print()

def contar_multiplos(lista):
    if len(lista) == 1:
        if lista[0] % 5 == 0 or lista[0] % 7 == 0:
            return 1
        return 0

    mitad = len(lista) // 2

    izquierda = contar_multiplos(lista[:mitad])
    derecha = contar_multiplos(lista[mitad:])

    return izquierda + derecha


n = int(input("Ingrese el tamaño N de la matriz cuadrada NxN: "))

matriz = crear_matriz(n)

mostrar_matriz(matriz)

lista_elementos = []
for fila in matriz:
    lista_elementos.extend(fila)

cantidad = contar_multiplos(lista_elementos)

print("\nCantidad de números múltiplos de 5 o 7:", cantidad)
