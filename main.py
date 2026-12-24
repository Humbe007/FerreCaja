
catalogo = { 
    "T001":  {"nombre": 'Tuerca 1/4"',     "precio": 5,   "stock": 200},
    "T002":  {"nombre": 'Tuerca 3/8"',     "precio": 6,   "stock": 120},
    "M001":  {"nombre": 'Martillo',        "precio": 150, "stock": 20},
    "TO001": {"nombre": 'Tornillo 1/4"',   "precio": 4,   "stock": 60},
    "TO002": {"nombre": 'Tornillo 3/8"',   "precio": 5,   "stock": 80},
    "S001":  {"nombre": 'Hoja de segueta', "precio": 10,  "stock": 42},
    "MS001": {"nombre": 'Motosierra',      "precio": 940, "stock": 4},
    "D001":  {"nombre": 'Desarmador cruz', "precio": 45,  "stock": 35},
    "P001":  {"nombre": 'Pinzas de corte', "precio": 110, "stock": 18},
    "C001":  {"nombre": 'Cinta métrica',   "precio": 75,  "stock": 25},
}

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
for item in catalogo:
    print(f"Código: {item}\t" + f"Objeto: {catalogo[item]["nombre"]}\t" + f"Precio: ${catalogo[item]["precio"]} MXN")

while True:
    
    objeto = input("\nCódigo del objeto deseado (o escriba 'fin' para terminar): ")    
    if objeto == "fin":
        break
    
    cantidad_añadida = input("Escriba la cantidad deseada (o escriba 'fin' para terminar): ")
    if cantidad_añadida == "fin":
                break
    cantidad_añadida = int(cantidad_añadida)
    
    
    stock = catalogo[objeto]["stock"]
    nombre_objeto = catalogo[objeto]["nombre"]
    
    cantidad_pedida = listado_de_cantidades[nombre_objeto]["cantidad"]
    cant_total = cantidad_pedida + cantidad_añadida
    
    if cant_total > stock:
        print(f"Stock insuficiente, quedan {stock-listado_de_cantidades[nombre_objeto]["cantidad"]}")
        continue
    
    listado_de_cantidades[nombre_objeto]["cantidad"] += cantidad_añadida
    
        
    
print(listado_de_cantidades)

compras = {}

for objeto in listado_de_cantidades:
    cantidad = listado_de_cantidades[objeto]["cantidad"]
    if cantidad > 0:
        compras[objeto] = cantidad
        
subtotal = 0

for objeto in compras:
    id = listado_de_cantidades[objeto]["id"]
    cant = compras[objeto]
    precio = catalogo[id]["precio"]
    
    valor = cant*precio
    
    subtotal += valor

iva = round(subtotal*0.16,2)
total = subtotal + iva

productos = ""
for objeto in compras:
    id = listado_de_cantidades[objeto]["id"]
    cant = compras[objeto]
    precio = catalogo[id]["precio"]

    productos += f"{compras[objeto]}\tx\t{objeto}\t${cant*precio}\n" 

ticket = f"""

=== Ticket - FerreTodo ===

    === Productos ===
{productos}
--------------------------
  Subtotal = ${subtotal}
       IVA = ${iva}
     Total = ${total}
"""
print(ticket)
