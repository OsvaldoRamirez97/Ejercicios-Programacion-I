#1. Realizar una función recursiva que calcule la suma de los primeros números naturales: 
def sumar_naturales(numero:int) -> int:
    resultado = numero
    if numero == 1:
        resultado = numero
    else:
        print(resultado)
        resultado = resultado + sumar_naturales(numero - 1)
    
    return resultado
    
#2. Realizar una función recursiva que calcule la potencia de un número: 

def  calcular_potencia(base: int, exponente:int) -> int:
    resultado = base
    if exponente == 0:
        resultado = 1
    else:
        resultado *= calcular_potencia(base, exponente - 1)
    return resultado


#3. Realizar una función recursiva que permita realizar la suma de los dígitos de un número: 

def sumar_digitos(numero:int) -> int:
    pass    

#4. Realizar una función para calcular el número de Fibonacci de un número ingresado por consola. La función deberá seguir el siguiente prototipo: 
# Definición: La sucesión de Fibonacci comienza con los números 0 y 1, y cada número subsecuente es la suma de los dos anteriores: 
# En donde: 
#   ● número: el número ingresado por el usuario mediante consola, utilizando nuestra función get_int(mensaje,mensaje_error,mínimo,máximo,reintentos) 

def calcular_fibonacci(numero:int) -> int:
    if numero == 0:
        resultado = numero
    elif numero == 1:
        resultado = numero
    else:
        previo = calcular_fibonacci(numero - 1)
        anterior = calcular_fibonacci(numero - 2)
        resultado = previo + anterior
        print(f'F({numero}) = {previo} + {anterior} = {resultado}')
    return resultado

print(f'El resultado final es:{calcular_fibonacci(6)}')