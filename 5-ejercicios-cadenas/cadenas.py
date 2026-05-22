# Ejercicio 1: Desarrollar una función que reciba una letra y una cadena. Debe retornar las veces que la letra está incluida en el texto. 
def contar_letras(leta: str, cadena: str) -> int:
    contador = 0
    for i in range(len(cadena)):
        if cadena[i] == leta:
            contador += 1
    
    return contador

# Ejercicio 2: Desarrollar una función que reciba una cadena y dos índices.  Se debe retornar la cadena que va entre las posiciones indicadas por los índices.  Si las posiciones no son válidas se debe informar. 
def sub_texto(texto: str, indice1: int, indice2: int) -> str:
    nuevo_texto = ''
    for i in range(indice1, indice2):
        nuevo_texto += texto[i]
    return nuevo_texto 

#Ejercicio 3: Desarrollar una función “char_at” que recibe una cadena y un número.  Se debe retornar el caracter en la posición indicada por el número si ésta es válida.  
def char_at(cadena: str, numero: int) -> chr:
    char = ''
    if numero >= 0 and numero < len(cadena):
        char = cadena[numero]
    else:
        print('El numero no es valido!')

    return char
