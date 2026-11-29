
def trabajar_conjuntos(lista1, lista2):
    conjunto1 = set(lista1)
    conjunto2 = set(lista2)

    resultado = {
        "Interseccion": conjunto1 & conjunto2,
        "Union": conjunto1 | conjunto2,
        "Diferencia simetrica": conjunto1 ^ conjunto2
    }

    return resultado


# Ejemplo de prueba
lista1 = [1, 2, 3, 4, 5]
lista2 = [4, 5, 6, 7, 8]

resultado = trabajar_conjuntos(lista1, lista2)

print(resultado)
