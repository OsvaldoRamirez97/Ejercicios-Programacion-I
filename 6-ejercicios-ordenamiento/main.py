#Ejercicio 4: Una startup desea analizar las estadísticas de los usuarios de su sitio de compras on-line recientemente lanzado al mercado para ello necesita un programa que le permita acceder a los datos relevados. Agregar los siguientes puntos al Menú de Opciones: 

#1 Importar Listas
from ordenamiento import *
from listas import *

def menu():
    opcion = ''
    cp = 8000

    juntar_listas = armar_lista(nombres, telefonos, mails, address, postalZip, region, country, edades)

    while opcion != 's':

        mostrar_menu()
        opcion = tomar_dato('Ingrese una opcion valida: \n', 'Reingrese la opcion: \n')
        
        #Listar los datos de los usuarios de México 
        if opcion == 'MX':
            lista_filtrada = filtrar_por_nacionalidad(juntar_listas, 'Mexico')
            print('Lista filtrada \n')
            mostrar_lista(lista_filtrada)
        
        #Listar los nombre, mail y teléfono de los usuarios de Brasil 
        elif opcion == 'BR':
            lista_filtrada = filtrar_por_nacionalidad(juntar_listas, 'Brazil')
            print('Lista filtrada \n')
            mostrar_lista2(lista_filtrada)
        
        #Listar los datos del/los usuario/s más joven/es 
        elif opcion == 'MJ':
            pass
        
        #Obtener un promedio de edad de los usuarios 
        elif opcion == 'PE':
            promedio = obtener_promedio(edades)
            print(f'Promedio de edad: \n {promedio}')

        #De los usuarios de Brasil, listar los datos del usuario de mayor edad 
        elif opcion == 'MJ':
            filtrar_longevo(juntar_listas)
        
        elif opcion == '':
            pass
        else: 
            print('Opcion no valida, reintente: ')
            mostrar_menu()

menu()