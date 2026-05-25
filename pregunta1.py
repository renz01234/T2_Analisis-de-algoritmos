import random

def buscar_max_min_multiplos_3(arreglo, indice, maximo, minimo):
    if indice == len(arreglo):
        return maximo, minimo

    if arreglo[indice] % 3 == 0:
        if maximo is None or arreglo[indice] > maximo:
            maximo = arreglo[indice]

        if minimo is None or arreglo[indice] < minimo:
            minimo = arreglo[indice]

    return buscar_max_min_multiplos_3(arreglo, indice + 1, maximo, minimo)


# Programa principal
n = int(input("Ingrese el tamaño del arreglo: "))

arreglo = []

for i in range(n):
    numero = random.randint(10, 9999)  
    arreglo.append(numero)

print("Arreglo generado:")
print(arreglo)

maximo, minimo = buscar_max_min_multiplos_3(arreglo, 0, None, None)

if maximo is None or minimo is None:
    print("No existen múltiplos de 3 en el arreglo.")
else:
    promedio = (maximo + minimo) / 2

    print("Máximo múltiplo de 3:", maximo)
    print("Mínimo múltiplo de 3:", minimo)
    print("Promedio entre máximo y mínimo:", promedio)