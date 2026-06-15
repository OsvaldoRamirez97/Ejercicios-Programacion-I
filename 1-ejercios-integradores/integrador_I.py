#Validaciones
def validar_tipo() -> str:
    tipo_producto = input('Ingrese el tipo de producto: ').lower()

    while tipo_producto != 'alimento' and tipo_producto != 'limpieza' and tipo_producto != 'perfumeria':
        tipo_producto = input('Tipo no valido! Reingrese el tipo de producto: ').lower()

    return tipo_producto

def validar_cantidad() -> int:
    cantidad_unidades = int(input('Ingrese la cantidad: '))

    while cantidad_unidades < 1 or cantidad_unidades > 20:
        cantidad_unidades = int(input('Solo se pueden comprar entre 1 y 20 unidades, reingrese cantidad: '))

    return cantidad_unidades

def validar_precio() -> float:
    precio_por_unidad = float(input('Ingrese el valor por unidad: '))
    while precio_por_unidad < 1:
        precio_por_unidad = float(input('Ingrese un valor mayor a 0: '))

    return precio_por_unidad

def validar_forma_pago() -> str:
    forma_de_pago = input('Ingrese su forma de pago: ').lower()

    while forma_de_pago != 'efectivo' and forma_de_pago != 'tarjeta' and forma_de_pago != 'transferencia':
        forma_de_pago = input('Forma no valida, reingrese su forma de pago: ')

    return forma_de_pago

#Calcular el importe total final con todos los descuentos aplicados.  

def calcular_descuento(monto: float, porcentaje: int) -> float :

    return monto * porcentaje / 100

#Calcular el promedio de precio unitario de todas las ventas.  

def calcular_promedio_unitario(total_bruto: float, total_unidades: int) -> float:
    precio_promedio_por_unidad = total_bruto / total_unidades

    return precio_promedio_por_unidad

def contar_tipos_de_pago(lista_de_pagos: list) -> str:
    contador_efectivo = 0
    contador_transferencia = 0
    contador_tarjeta = 0
    
    for i in range(len(lista_de_pagos)):
        if lista_de_pagos[i] == 'transferencia':
            contador_transferencia += 1
        elif lista_de_pagos[i] == 'tarjeta':
            contador_tarjeta += 1
        else:
            contador_efectivo += 1


    if contador_tarjeta > contador_transferencia:
        if contador_tarjeta > contador_efectivo:
            mas_utilizado = 'tarjeta'
        else:
            mas_utilizado = 'efectivo'
    elif contador_transferencia > contador_efectivo:
        mas_utilizado = 'transferencia'
    else:
        mas_utilizado = 'efectivo'

    return mas_utilizado 

def registrar_venta():
   lista_de_venta = []
   tipo_de_producto = validar_tipo()
   cantidad = validar_cantidad()
   precio_por_unidad = validar_precio()
   forma_de_pago = validar_forma_pago()

   lista_de_venta.append(tipo_de_producto)
   lista_de_venta.append(cantidad)
   lista_de_venta.append(precio_por_unidad)
   lista_de_venta.append(forma_de_pago)

   return lista_de_venta

def mostrar_registro_de_venta(lista: list) -> None:
    print(f'''
        Tipo de producto: {lista[0]}
        Cantidad: {lista[1]}
        Precio: ${lista[2]}
        Forma de pago: {lista[3]}
    ''')

def registrar_todas_las_ventas():
    contador_productos = 0
    total_bruto = 0
    total_descuento = 0
    lista_de_pagos = []
    venta_mas_cara = 0
    
    for i in range(25):
        venta = registrar_venta()
        print(f'Producto numero{i + 1}: ')
        mostrar_registro_de_venta(venta)
        contador_productos += venta[1]
        lista_de_pagos.append(venta[3])
        precio_venta_actual = venta[1] * venta[2]
        total_bruto += (precio_venta_actual)

        if venta[3] == 'tarjeta':
            total_descuento += (precio_venta_actual)
            if precio_venta_actual > venta_mas_cara:
                venta_mas_cara = precio_venta_actual
        elif venta[3] == 'transferencia':
            total_descuento += (precio_venta_actual)
            total_descuento -= calcular_descuento((precio_venta_actual), 5)
        else:
            total_descuento +=(precio_venta_actual)

    pago_mas_utilizado = contar_tipos_de_pago(lista_de_pagos)
    promedio_por_unidad = calcular_promedio_unitario(total_bruto, contador_productos)

    if contador_productos > 400:
        total_descuento -= calcular_descuento(total_descuento, 20)
    elif contador_productos > 200:
        total_descuento -= calcular_descuento(total_descuento, 10)

    print(f'''
            El precio bruto es: {total_bruto}
            El precio con descuento es: {total_descuento}
            La venta mas cara con tarjeta fue: {venta_mas_cara}
            El promedio por unidad fue: {promedio_por_unidad}
            La forma de pago mas utilizada fue: {pago_mas_utilizado}
        ''')
    
registrar_todas_las_ventas()