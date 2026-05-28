# 1) Crear una función que reciba como parámetro una cadena y determine la
# cantidad de vocales que hay de cada una (individualmente). La función
# retornará una matriz indicando en la columna 1 cada vocal, y en la columna 2
# la cantidad.
# Por ej:
# cadena = “murcielaguito”
# “a” 1
# “e” 1
# “i” 2
# “o” 1
# “u” 2

def contar_vocales(cadena: str):
    a = 0
    e = 0
    i = 0
    o = 0
    u = 0

    #Utilizo el for con "j" porque se mezcla con la letra "i"
    for j in range(len(cadena)):
        if cadena[j].lower() == 'a':
            a += 1
        elif cadena[j].lower() == 'e':
            e += 1
        elif cadena[j].lower() == 'i':
            i += 1
        elif cadena[j].lower() == 'o':
            o += 1
        elif cadena[j].lower() == 'u':
            u += 1
    print(f'La palabra {cadena} posee {a} a, {e} e, {i} i, {o} o y {u} u')


# 2) Crear una función que reciba una cadena y un caracter. La función deberá
# devolver el índice en el que se encuentre la primera incidencia de dicho
# caracter, o -1 en caso de que no esté.

def buscar_primer_indice(cadena: str, letra: str) :
    indice = -1
    for i in range(len(cadena)):
        if cadena[i] == letra:
            indice = i
            break

    if indice == -1:
        print(f'No se encontro la letra {letra} en la palabra {cadena}')
    else:
        print(f'El primer indice de la letra {letra} en la palabra {cadena} es: {indice}')


# 3) Crear una función que reciba como parámetro una cadena y determine si la
# misma es o no un palíndromo. Deberá retornar un valor booleano indicando
# lo sucedido.

def verificar_palindromo(palabra: str) -> bool:
    palabra_al_revez = ''
    for i in range(len(palabra)-1, -1, -1):
        palabra_al_revez += palabra[i]

    return palabra == palabra_al_revez

# 4) Crear una función que reciba como parámetro una cadena y suprima los
# caracteres repetidos.

def suprimir_repetidos(cadena: str) -> str:

    nueva_cadena = ""

    for i in range(len(cadena)):

        repetido = False

        for j in range(len(nueva_cadena)):

            if cadena[i] == nueva_cadena[j]:
                repetido = True

        if repetido == False:
            nueva_cadena += cadena[i]

    return nueva_cadena

# 5) Crear una función que reciba una cadena por parámetro y suprima las
# vocales de la misma.
def suprimir_vocales(cadena: str) -> str:
    nueva_cadena = ''
    for i in range(len(cadena)):
        if cadena[i] != 'a' and cadena[i] != 'e' and cadena[i] != 'i' and cadena[i] !='o' and cadena[i] !='u':
            nueva_cadena += cadena[i]
    return nueva_cadena

# 6) Crear una función para contar cuántas veces aparece una subcadena dentro de una cadena.

def contar_subcadena(cadena: str, subcadena: str) -> int:

    contador = 0

    for i in range(len(cadena) - len(subcadena) + 1):

        coincide = True

        for j in range(len(subcadena)):

            if cadena[i + j] != subcadena[j]:
                coincide = False

        if coincide == True:
            contador += 1

    return contador
