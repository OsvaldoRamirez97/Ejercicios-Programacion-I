#Ejercicio 1: Dadas las siguientes listas:  Desarrollar una función que realice el ordenamiento de las listas por nombre de manera ascendente. 
from listas import *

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

print(ordenar_nombres(nombres_ejercicio_1, edades_ejercicio_1))
# Ejercicio 2: Desarrollar una función que realice el ordenamiento de las listas por nombre de manera ascendente, si el nombre es el mismo, debe ordenar por puntos de manera descendente. 

def ordenar_materias(materias: list, puntos: list):

    for i in range(len(materias) - 1):

        for j in range(i + 1, len(materias)):

            if materias[i] > materias[j] or \
               (materias[i] == materias[j] and puntos[i] < puntos[j]):

                aux = materias[i]
                materias[i] = materias[j]
                materias[j] = aux

                aux = puntos[i]
                puntos[i] = puntos[j]
                puntos[j] = aux
    return materias, puntos

print(ordenar_materias(nombres_ejercicio_2, puntos_ejercicio_2))
# Ejercicio 3: Desarrollar una función que realice el ordenamiento de las listas por apellido de manera ascendente, si el apellido es el mismo, debe ordenar por nombre de manera ascendente, si el nombre también es el mismo, debe ordenar por nota de manera descendente. 


def ordenar_estudiantes(estudiantes: list,
                         apellidos: list,
                         notas: list):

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

print(ordenar_estudiantes(nombres_ejercicio_3, apellidos_ejercicio_3, notas_ejercicio_3))

#Ejercicio 4: Una startup desea analizar las estadísticas de los usuarios de su sitio de compras on-line recientemente lanzado al mercado para ello necesita un programa que le permita acceder a los datos relevados. Agregar los siguientes puntos al Menú de Opciones: 


#1-Importar listas 2-Listar los datos de los usuarios de México 




#3-Listar los nombre, mail y teléfono de los usuarios de Brasil 



#4-Listar los datos del/los usuario/s más joven/es 



#5-Obtener un promedio de edad de los usuarios 



#6-De los usuarios de Brasil, listar los datos del usuario de mayor edad 



#7-Listar los datos de los usuarios de México y Brasil cuyo código postal sea mayor a 8000 



#8-Listar nombre, mail y teléfono de los usuarios italianos mayores a 40 años. 



#9-Listar los datos de los usuarios de México ordenados por nombre 



#10-Listar los datos del/los usuario/s más joven/es ordenados por edad de manera ascendente (Si la edad se repite, ordenar por nombre de manera ascendente) 



#11-Listar los datos de los usuarios de México y Brasil cuyo código postal sea mayor a 8000 ordenado por nombre y edad de manera descendente Ejercicio 


#8: Crear una función para cada opción de menú. Ejercicio 



#9: Desarrollar las funciones en una biblioteca. Nota: No se podrá acceder a ninguna opción de menú si no se realizó la importación de las listas