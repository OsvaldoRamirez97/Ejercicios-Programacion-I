"""
Consigna  

Una cadena de supermercados desea desarrollar un sistema para registrar la venta diaria de productos en distintas sucursales. Se sabe que se realizarán 25 ventas.  

Por cada venta se deben ingresar los siguientes datos:  
    ● Tipo de producto (alimento, limpieza, perfumería)   
    ● Cantidad de unidades vendidas (entre 1 y 20)   
    ● Precio unitario (mayor a 0)   
    ● Forma de pago (efectivo, tarjeta, transferencia)   

Se debe validar cada dato ingresado.  

Consideraciones:  
    ● Si la cantidad total de unidades vendidas supera las 200, se aplica un descuento del 10% sobre el total bruto.   
    ● Si supera las 400 unidades, el descuento será del 20%.   
    ● Las ventas pagadas en efectivo tienen un 5% de descuento adicional sobre el subtotal de esa venta.   

Se pide:
    1- Calcular el importe total bruto sin descuentos.  
    2- Calcular el importe total final con todos los descuentos aplicados.  
    3- Informar la venta más cara hecha con tarjeta.  
    4- Calcular el promedio de precio unitario de todas las ventas.  
    5- Informar cuál fue la forma de pago más utilizada.  

"""

contador_ventas = 0
alimento = 0 
limpieza = 0
perfumeria = 0