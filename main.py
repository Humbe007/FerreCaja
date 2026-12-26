import modulos.inventario as iv
import modulos.ventas as vn
import modulos.utils  as uti

from datetime import datetime
 
# Configuración

ruta_productos = "productos.csv"
ruta_ventas = "ventas.csv"
IVA = 0.16

# 
ticket_time,ventas_time = uti.actual_time()

csv = iv.leer_csv(ruta_productos)

# Imprimiendo el catálogo al usuario

print ("Catalogo:")
print(csv)


ventas = iv.imprimir_menu(csv)
        
print(ventas)    
ventas = {}

for objeto in listado_de_cantidades:
    cantidad = listado_de_cantidades[objeto]["cantidad"]
    if cantidad > 0:
        ventas[objeto] = cantidad

subtotal = 0.0

for objeto in ventas:
    id = listado_de_cantidades[objeto]["id"]
    cant = ventas[objeto]
    precio = csv.loc[csv["nombre"] == objeto,"precio"].item()
    
    valor = cant*precio
    
    subtotal += valor

iva = round(subtotal*IVA,2)
total = subtotal + iva

productos = ""
for objeto in ventas:
    id = listado_de_cantidades[objeto]["id"]
    cant = ventas[objeto]
    precio = csv.loc[csv["nombre"] == objeto,"precio"].item()
    productos += f"{ventas[objeto]}\tx\t{objeto}\t${cant*precio}\n" 

vn.guardar_venta(ruta_ventas,ventas_time,total)

ticket = f"""

=== Ticket - FerreTodo ===
Time:\t{ticket_time}

    === Productos ===
{productos}
--------------------------
  Subtotal = ${round(subtotal,2)}
       IVA = ${iva}
     Total = ${round(total,2)}
"""
print(ticket)


