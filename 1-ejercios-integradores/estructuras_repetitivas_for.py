def mostrar_secuencia_numerica(maximo:int, minimo: int = 0, paso: int = 1):
    for i in range(minimo, maximo + 1, paso) :
        print(i)

#1. Mostrar los números ascendentes desde el 1 al 10
mostrar_secuencia_numerica(10)

#2. Mostrar los números descendentes desde el 10 al 1
mostrar_secuencia_numerica(-1, 10 , -1)

#3. Ingresar un número. Mostrar los números desde 0 hasta el número ingresado.
def pedir_numero_maximo():
    maximo = int(input('Hasta que numero queres contar?: '))
    while maximo < 0:
        maximo = int(input('Tenes que ingresar un numero mayor a 0: '))
    
    mostrar_secuencia_numerica(maximo, 0, 1)

pedir_numero_maximo()

#4. Ingresar un número y mostrar la tabla de multiplicar de ese número.
def mostrar_multiplos():
    base = int(input('Que tabla de multiplicar quiere ver?: '))
    final = base * 10

    mostrar_secuencia_numerica(final, 0, base)


mostrar_multiplos()

#5. Se ingresan un máximo de 10 números o hasta que el usuario ingrese el número 0. Mostrar la suma y el promedio de todos los números.
def promediar_numeros(): 
    lista_numeros = []
    contador = 0
    cantidad_de_numeros = 0
    for i in range(10):
        numero = int(input(f'Ingrese el numero {i+1}: '))
        if numero == 0:
            break
        else:
            lista_numeros.append(numero)
            contador += numero
            cantidad_de_numeros = i + 1

    print(f'La suma de numeros es: {contador}')
    print(f'El promedio de numeros es: {contador / cantidad_de_numeros}')

promediar_numeros()

#6. Imprimir los números múltiplos de 3 entre el 1 y el 10 (*)
def imprimir_multiplos_de_3():
    for i in range(1, 10):
        if i % 3 == 0:
            print(i)

mostrar_secuencia_numerica(10, 3, 3)

imprimir_multiplos_de_3()
# 7. Mostrar los números pares que hay desde la unidad hasta el número 50 (*)
def mostrar_pares_hasta_50():
    for i in range(1,51):
        if i % 2 == 0:
            print(i)

mostrar_pares_hasta_50()

mostrar_secuencia_numerica(50, 2, 2)

#8. Realizar un programa que permita mostrar una pirámide de números. 
def armar_piramide():
    numero = int(input('Ingrese un numero para armar la piramide: '))
    secuencia_actual = ''

    for i in range(1, numero + 1):
        secuencia_actual += str(i)
        print(secuencia_actual)

armar_piramide()


#9. Ingresar un número. Mostrar todos los divisores que hay desde el 1 hasta el número ingresado. Mostrar la cantidad de divisores encontrados.
def mostrar_divisores():
    numero = int(input('Ingrese un numero: '))
    contador = 0

    for i in range(1, numero + 1):
        if numero % i == 0:
            print(i)
            contador += 1

    print(f'Cantidad de divisores: {contador}')

#10.Ingresar un número. Determinar si el número es primo o no.
def identificar_primo(num: int) -> bool:
    es_primo = True
    if num <= 1:
        es_primo = False 
    
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            es_primo = False  

    return es_primo

identificar_primo(4)

#11.Ingresar un número. Mostrar cada número primo que hay entre el 1 y el número ingresado. Informar cuántos números primos se encontraron.   

def mostrar_secuencia_de_primos():
    final = int(input('Ingrese el numero mas alto del recorrido: '))
    contador = 0

    for i in range(1, final): 
        if identificar_primo(i):
            print(i)
            contador += 1
    print(f'Se encotraron {contador} numeros primos!')

mostrar_secuencia_de_primos()