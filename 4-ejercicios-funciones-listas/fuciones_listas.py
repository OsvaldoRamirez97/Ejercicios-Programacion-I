from lista_personas import *
#Ejercicio 1: Desarrollar una función que pida 10 nombres de manera secuencial, los guarde en una lista y la retorne.  El programa principal debe invocar a la función y mostrar por pantalla el retorno. 

def armar_lista() -> list:
    lista_de_nombres =[]
    for i in range(10):
        nombre = input(f'Ingrese nombre nº{i + 1}: ')
        lista_de_nombres.append(nombre)
    return lista_de_nombres

#Ejercicio 2: Desarrollar una función que inicialice una lista de 10 números en 0, pida posición y número a guardar al usuario, lo guarde en una lista en la posición solicitada aleatoriamente y la retorne.  El programa principal debe invocar a la función y mostrar por pantalla el retorno. 

def cambiar_numero() -> list:
    lista = [0, 0 , 0, 0, 0 , 0, 0, 0 , 0, 0]
    numero = int(input('Ingrese un numero(0-9): '))
    posicion = int(input('Ingrese una posicion(0-9): '))
    while posicion < 0 or posicion > 9:
        posicion = int(input('Reingrese una posicion(0-9): '))
    lista[posicion] = numero
    return lista

#Ejercicio 3: Desarrollar una función que pida 10 números dentro de un rango especificado, validar los números solicitados dentro de ese rango, guardar en una lista y retornarla.  El programa principal debe invocar a la función y mostrar por pantalla el retorno. 

def pedir_numeros(min: int, max: int) -> list:
    lista_numeros = []
    for i in range(10):
        numero = int(input(f'Ingrese un numero en el rango ({min} - {max}): '))
        while numero < min or numero > max:
            numero = int(input(f'Reingrese un numero en el rango ({min} - {max})'))
        lista_numeros.append(numero)
    return lista_numeros

#Ejercicio 4: Desarrollar una función que reciba por parámetro, una lista de números y un número especificado.  La misma debe buscar el número especificado en la lista y retornar “True” si existe. 

def verificar_numero(lista: list, numero: int) -> bool:
    esta_en_lista = False
    for i in range(len(lista)):
        if numero == lista[i]:
            esta_en_lista = True
            break
    return esta_en_lista

#Ejercicio 5: Dadas las siguientes listas: Desarrollar una función que reciba por parámetro la lista de edades, busque a las personas de menor edad (puede ser más de una) y las retorne.  El programa principal deberá mostrar nombre y edad de los menores. 

lista_nombres=["Ana","Luis","Juan","Sol","Roberto","Sonia","Ulises","Sofia","Maria","Pedro","Antonio", "Eugenia", "Soledad", "Mario", "Mariela"] 
lista_edades = [23,45,34,23,46,23,45,67,37,68,25,55,45,27,43]

def imprimirLista(lista: list, edad: int, titulo:str) -> None:
    
    print(titulo)
    
    for i in range(len(lista)):
        print(f'{lista[i]} tiene {edad} años')

def buscar_mas_bajo( numeros: list) -> int:
    mas_bajo = numeros[0]
    for i in range(1, len(numeros)):
        if numeros[i] < mas_bajo:
            mas_bajo = numeros[i]

    return mas_bajo

def buscar_nombres_por_edad(numero:int, lista_numeros:list, lista_de_nombres:list) -> list:
    nombres_encontrados = []
    for i in range(len(lista_numeros)):
        if lista_numeros[i] == numero: 
            nombres_encontrados.append(lista_de_nombres[i])

    return nombres_encontrados

edad = buscar_mas_bajo(lista_edades)
nombres_mas_jovenes = buscar_nombres_por_edad(edad, lista_edades, lista_nombres)

imprimirLista(nombres_mas_jovenes, edad, 'La lista de menores es: ')