
import string

def contar_palabras(palabras, ruta):
    frecuencias = {}

    with open(ruta, "r", encoding="utf-8") as archivo:
        texto = archivo.read().lower()

    for signo in string.punctuation:
        texto = texto.replace(signo, "")

    palabras_texto = texto.split()

    for palabra in palabras:
        palabra = palabra.lower()
        frecuencias[palabra] = palabras_texto.count(palabra)

    return frecuencias


# Programa de prueba
palabras = ["Python", "datos", "hola"]

resultado = contar_palabras(palabras, "texto.txt")

for palabra in sorted(resultado):
    print(palabra, ":", resultado[palabra])
