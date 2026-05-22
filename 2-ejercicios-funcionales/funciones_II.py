import math

#1. Escribir una función que calcule el área de un rectángulo. La función recibe la base y la altura y retorna el área

def calcularAreaReactangulo(base: int | float, altura: int | float) -> int | float:
    return base * altura

#2. Escribe una función que calcule el área de un círculo. La función debe recibir el radio como parámetro y devolver el área. 

def calcularAreaCirculo(radio: int | float) -> int | float:
    return math.pi * (radio ** 2)

#3. Crea una función que verifique si un número dado es par o impar. La función debe imprimir un mensaje indicando si el número es par o impar. 

def verificarNumeroPar(numero: int):
    if numero % 2 == 0:
        print(f'El numero {numero} es par')
    else:
        print(f'El numero {numero} es impar')

#4. Crea una función que verifique si un número dado es par o impar. La función retorna True si el número es par, False en caso contrario. 

def validarNumeroPar(numero: int) -> bool:
    return numero % 2 == 0

#5. Define una función que encuentre el máximo de tres números. La función debe aceptar tres argumentos y devolver el número más grande. 

def numeroMasGrande(num1: int | bool, num2: int | bool, num3: int | bool) -> int | bool:
    if num1 > num2:
        if num1 > num3:
            numeroMasAlto = num1
        else:
            numeroMasAlto = num3
    else: 
        if num2 > num3:
            numeroMasAlto = num2
        else:
            numeroMasAlto = num3

    return numeroMasAlto

#6. Diseña una función que calcule la potencia de un número. La función debe recibir la base y el exponente como argumentos y devolver el resultado. 
def calcularPotencia (base:int, exponente: int) -> int:
    return base ** exponente

#7. Crear una función que reciba un número y retorne True si el número es primo, False en caso contrario.
def verificarSiEsPrimo(numero: int) -> bool:
    esPrimo = True
    if numero > 3:
        if numero % 2 == 0:
            esPrimo = False
        elif numero % 3 == 0:
            esPrimo = False
    return esPrimo

print(verificarSiEsPrimo(13))

#8. Crear una función que (utilizando la función del punto 11 de la guía de For), muestre todos los números primos comprendidos entre entre la unidad y un número ingresado como parámetro. La función retorna la cantidad de números primos encontrados. 

#9. Crear una función que imprima la tabla de multiplicar de un número recibido como parámetro. La función debe aceptar parámetros opcionales (inicio y fin) para definir el rango de multiplicación. Por defecto es del 1 al 10. 

#10. Crear una función que le solicite al usuario el ingreso de un número entero y lo retorne.

#11. Crear una función que le solicite al usuario el ingreso de un número flotante y lo retorne.

#12. Crear una función que le solicite al usuario el ingreso de una cadena y la retorne. 

#13. Especializar las funciones del punto 10, 11, 12 para hacerlas reutilizables. Agregar validaciones. 