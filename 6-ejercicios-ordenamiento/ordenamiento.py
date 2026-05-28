from listas import *

#Ejercicio 1: Dadas las siguientes listas:  Desarrollar una función que realice el ordenamiento de las listas por nombre de manera ascendente. 

def ordenar_nombres(nombres: list, edades: list):
    for i in range(len(nombres) - 1):
        for j in range(i + 1, len(nombres)):
            if nombres[i] > nombres[j]:
                aux = nombres[i]
                nombres[i] = nombres[j]
                nombres[j] = aux
                aux = edades[i]
                edades[i] = edades[j]
                edades[j] = aux
    return nombres, edades

# print(ordenar_nombres(nombres_ejercicio_1, edades_ejercicio_1))
# Ejercicio 2: Desarrollar una función que realice el ordenamiento de las listas por nombre de manera ascendente, si el nombre es el mismo, debe ordenar por puntos de manera descendente. 

def ordenar_ascendente(texto: list, numero: list):

    for i in range(len(texto) - 1):

        for j in range(i + 1, len(texto)):

            if texto[i] > texto[j] or \
               (texto[i] == texto[j] and numero[i] < numero[j]):

                aux = texto[i]
                texto[i] = texto[j]
                texto[j] = aux

                aux = numero[i]
                numero[i] = numero[j]
                numero[j] = aux
    return texto, numero

# print(ordenar_ascendente(nombres_ejercicio_2, puntos_ejercicio_2))
# Ejercicio 3: Desarrollar una función que realice el ordenamiento de las listas por apellido de manera ascendente, si el apellido es el mismo, debe ordenar por nombre de manera ascendente, si el nombre también es el mismo, debe ordenar por nota de manera descendente. 


def ordenar_estudiantes(estudiantes: list, apellidos: list, notas: list) -> list:

    for i in range(len(estudiantes) - 1):

        for j in range(i + 1, len(estudiantes)):

            if apellidos[i] > apellidos[j] or \
            (apellidos[i] == apellidos[j] and estudiantes[i] > estudiantes[j]) or \
            (apellidos[i] == apellidos[j] and estudiantes[i] == estudiantes[j] and notas[i] < notas[j]):

                aux = apellidos[i]
                apellidos[i] = apellidos[j]
                apellidos[j] = aux

                aux = estudiantes[i]
                estudiantes[i] = estudiantes[j]
                estudiantes[j] = aux

                aux = notas[i]
                notas[i] = notas[j]
                notas[j] = aux
                
    return estudiantes, apellidos, notas

# print(ordenar_estudiantes(nombres_ejercicio_3, apellidos_ejercicio_3, notas_ejercicio_3))

#4 Entiendo que son las opciones que entrar en el menu.

def mostrar_menu():
    print("MX - Usuarios de Mexico")
    print("BR - Usarios Brasil")
    print("MJ - Mas Jovenes")
    print("PE - Promedio de Edad")
    print("UM - Usuario de Brasil de mayor edad")
    print("MB - Usuarios de Mex y Bra con CP mayor a 8000")    
    print("IM - Italianos mayores de 40")    
    print("SR - Salir")    
    print('\n')

def tomar_dato (texto1: str = 'Ingrese dato:', texto2: str = 'Reingrese dato: ') -> any:
    dato = input(texto1)
    
    while dato == '':
        dato = input(texto2)
    
    return dato

def armar_lista(nombres:list, telefonos:list, mails:list, address:list, postalZip:list, region:list, country:list, edades:list) -> list:
    lista_de_listas = []
    for i in range(len(nombres)):
        lista_de_listas.append([nombres[i], telefonos[i], mails[i], address[i], postalZip[i], region[i], country[i], edades[i]])

    return lista_de_listas

def mostrar_lista(lista: list) :
    for i in range(len(lista)):
        print(f'Nombre: {lista[i][0]}')
        print(f'Telefono: {lista[i][1]}')
        print(f'Mail: {lista[i][2]}')
        print(f'Address: {lista[i][3]}')
        print(f'Postal Zip: {lista[i][4]}')
        print(f'Region: {lista[i][5]}')
        print(f'Pais: {lista[i][6]}')
        print(f'Edad: {lista[i][7]}')
        print('\n')

def mostrar_lista2(lista: list) :
    for i in range(len(lista)):
        print(f'Nombre: {lista[i][0]}')
        print(f'Mail: {lista[i][2]}')
        print(f'Telefono: {lista[i][1]}')
        print('\n')


def filtrar_por_nacionalidad(lista: list, nacionalidad: str) -> list:
    lista_filtrada = []
    
    for i in range(len(lista)):
        if lista[i][6].lower() == nacionalidad.lower():
            lista_filtrada.append(lista[i])

    return lista_filtrada

juntar_listas = armar_lista(nombres, telefonos, mails, address, postalZip, region, country, edades)

def filtrar_mayor(lista: list, num: int, indice: int) -> list: 
    lista_filtrada = []
    
    for i in range(len(lista)):
        if lista[i][indice] > num:
            lista_filtrada.append(lista[i])
    
    return lista_filtrada

def filtrar_mas_joven(lista: list) -> list: 
    mas_joven = lista[0]
    lista_filtrada = []
    
    for i in range(1, len(lista)):
        if lista[i][7] < mas_joven[7]:
            lista_filtrada.append(lista[i])
    
    return lista_filtrada


def obtener_promedio(lista: list) -> bool:
    suma_de_edades = 0
    for i in range(len(lista)):
        suma_de_edades += lista[i]

    promedio = suma_de_edades / len(lista)

    return promedio

def filtrar_longevo(lista: list) :
    lista_filtrada = filtrar_por_nacionalidad(lista, 'Brazil')
    indice_del_mayor = 0
    for i in range(1, len(lista_filtrada)):
        if lista_filtrada[i][7] > lista_filtrada[indice_del_mayor][7]:
            indice_del_mayor = i

    print('Usuario de mayor edad: \n')
    mostrar_lista([lista_filtrada[indice_del_mayor]])

def filtrar_postal(lista: list, num: int):
    lista_mexico = filtrar_por_nacionalidad(lista, 'Mexico')
    lista_brasil = filtrar_por_nacionalidad(lista, 'Brazil')
    lista_filtrada = []

    for i in range(len(lista_mexico)):
        if lista_mexico[i][4] > num:
            lista_filtrada.append(lista_mexico[i])
    
    for i in range(len(lista_brasil)):
        if lista_brasil[i][4] > num:
            lista_filtrada.append(lista_brasil[i])


    print(f'Ususario con CP mayor a {num}: \n')
    mostrar_lista(lista_filtrada)

filtrar_postal(juntar_listas, 8000)

def ordenar_descendente(texto: list, numero: list):
    for i in range(len(texto) - 1):

        for j in range(i + 1, len(texto)):

            if texto[i] < texto[j] or \
               (texto[i] == texto[j] and numero[i] > numero[j]):

                aux = texto[i]
                texto[i] = texto[j]
                texto[j] = aux

                aux = numero[i]
                numero[i] = numero[j]
                numero[j] = aux
    return texto, numero

