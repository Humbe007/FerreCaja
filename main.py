import modulos.inventario as iv
import modulos.ventas as vn
from datetime import datetime

ruta_productos = "productos.csv"
ruta_ventas = "ventas.csv"
ahora = datetime.now()
ahora_ticket = ahora.strftime("%d/%m/%Y %I/%M PM")
ahora_ventas = ahora.strftime("%d-%m-%Y %H:%M")

csv = iv.leer_csv(ruta_productos)

listado_de_cantidades = { 
    'Tuerca 1/4"':     {"cantidad": 0, "id" : "T001"},
    'Tuerca 3/8"':     {"cantidad": 0, "id" : "T002"},
    'Martillo':        {"cantidad": 0, "id" : "M001"},
    'Tornillo 1/4"':   {"cantidad": 0, "id" : "TO001"},
    'Tornillo 3/8"':   {"cantidad": 0, "id" : "TO002"},
    'Hoja de segueta': {"cantidad": 0, "id" : "S001"}, 
    'Motosierra':      {"cantidad": 0, "id" : "MS001"},
    'Desarmador cruz': {"cantidad": 0, "id" : "D001"},
    'Pinzas de corte': {"cantidad": 0, "id" : "P001"},
    'Cinta métrica':   {"cantidad": 0, "id" : "C001"},
    }

print ("Catalogo:")
print(csv)

while True:
    
    codigo = input("\nCódigo del objeto deseado (o escriba 'fin' para terminar): ")    
    if codigo == "fin":
        break
    
    cantidad_añadida = input("Escriba la cantidad deseada (o escriba 'fin' para terminar): ")
    if cantidad_añadida == "fin":
                break
    cantidad_añadida = int(cantidad_añadida)
    
    
    stock = csv.loc[codigo,"stock"]
    nombre_objeto = csv.loc[codigo,"nombre"]
    
    cantidad_pedida = listado_de_cantidades[nombre_objeto]["cantidad"]
    cant_total = cantidad_pedida + cantidad_añadida
    
    if cant_total > stock:
        print(f"Stock insuficiente, quedan {stock-listado_de_cantidades[nombre_objeto]["cantidad"]}")
        continue
    
    listado_de_cantidades[nombre_objeto]["cantidad"] += cantidad_añadida
    
        
    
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

iva = round(subtotal*0.16,2)
total = subtotal + iva

productos = ""
for objeto in ventas:
    id = listado_de_cantidades[objeto]["id"]
    cant = ventas[objeto]
    precio = csv.loc[csv["nombre"] == objeto,"precio"].item()
    productos += f"{ventas[objeto]}\tx\t{objeto}\t${cant*precio}\n" 

vn.guardar_venta(ruta_ventas,ahora_ventas,total)

ticket = f"""

=== Ticket - FerreTodo ===
Time:\t{ahora_ticket}

    === Productos ===
{productos}
--------------------------
  Subtotal = ${round(subtotal,2)}
       IVA = ${iva}
     Total = ${round(total,2)}
"""
print(ticket)


