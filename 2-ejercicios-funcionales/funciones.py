#Ejercicio 3-1: Crear una función que muestre por pantalla el número que recibe como parámetro. 

def mostrar_numero(num:int):
    print(f'El numero ingresado fue: {num}')

#Ejercicio 3-2: Crear una función que pida el ingreso de un número y lo retorne. 
def pedirNumero() -> int:
    num = int(input("Ingrese un numero: "))
    mostrar_numero(num)
    return num

# Ejercicio 3-3: Crear una función que permita determinar si un número es par o no. La función retorna “True” en caso afirmativo y “False en caso contrario. Probar en el programa principal realizando la invocación o llamada

def verificar_numero_par(num: int) -> bool:
    return num % 2 != 0

#Ejercicio 3-4: Especializar la función del punto 3.1 y 3.2 para que valide el número en un rango determinado pasado por parámetro “desde”-“hasta”. 

def validarNumero(desde, hasta) -> int:
    
    print(f'Ingrese un numero valido entre({desde} y {hasta}):')
    
    numero = pedirNumero()

    while numero < desde or numero > hasta:
        print(f'Ingrese un numero valido entre ({desde} y {hasta}):')
        numero = pedirNumero()

    print('Numero ingresado con exito!')

    return numero

"""
Ejercicio 3-5: Realizar un programa en donde se puedan utilizar los prototipos de la función Restar en sus 4 combinaciones. 
     Restar1(int, int)->int: 
     Restar2()->int: 
     Restar3(int, int): 
     Restar4():  
"""
def restar1(numero1: int, numero2: int) -> int:
    resultado = numero1 - numero2
    return resultado


def restar2() -> int:
    numero1 = int(input("Ingrese el primer numero: "))
    numero2 = int(input("Ingrese el segundo numero: "))

    resultado = numero1 - numero2
    return resultado


def restar3(numero1: int, numero2: int):
    resultado = numero1 - numero2
    print(f"El resultado es: {resultado}")


def restar4():
    numero1 = int(input("Ingrese el primer numero: "))
    numero2 = int(input("Ingrese el segundo numero: "))

    resultado = numero1 - numero2

    print(f"El resultado es: {resultado}")



#Ejercicio 3-6: Realizar un programa que: asigne a la variable numero1 un valor solicitado al usuario, valide el mismo entre 10 y 100, realice un descuento del 5% a dicho valor a través de una función llamada realizarDescuento(). Mostrar el resultado por pantalla.  Atención: pueden reutilizarse funciones ya creadas. 

def realizarDescuento(valor:int)-> float :
    return valor * 0.95

def mostrarValorConDescuento():
    num = validarNumero(10, 100)

    print(f'El valor ingresado con 5% de descuento es: {realizarDescuento(num)}')

#Ejercicio 3-7: Realizar un programa que: asigne a las variables numero1 y numero2 los valores solicitados al usuario, valide los mismos entre 10 y 100, asigne a la variable operacion el valor solicitado al usuario: 's'-sumar, 'r'-restar (validar), realice la operación de dichos valores a través de una función. Mostrar el resultado por pantalla. 

def pedirDato(texto: str) -> any:
    dato = input(texto)
    return dato


def realizarCalculo():
    numero1 = validarNumero(10, 100)
    numero2 = validarNumero(10, 100)
    operacion = pedirDato("Ingrese  's' para sumar, 'r' para restar: ").lower()

    while operacion != 's' and operacion != 'r' :
        print('Ingrese un dato valido (s para sumar, r para restar): ')
        operacion = pedirDato("Ingrese  's' para sumar, 'r' para restar: ").lower()

    if operacion == 's':
        resultado = numero1 + numero2
    else: 
        resultado = numero1 - numero2

    print(f"El resultado es: {resultado}")

realizarCalculo()