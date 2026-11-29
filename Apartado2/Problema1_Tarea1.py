
def procesar_lista(numeros):
    lista = []

    for numero in numeros:
        if numero >= 0:
            lista.append(numero)

    lista = list(set(lista))
    lista.sort()

    return lista


# Ejemplo
numeros = [4, -1, 2, 4, 3, -5, 2]

print(procesar_lista(numeros))
