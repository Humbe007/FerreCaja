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

print ("Catalogo:")
for item in catalogo:
    print(f"Código: {item}\t" + f"Objeto: {catalogo[item]["nombre"]}\t" + f"Precio: {catalogo[item]["precio"]} MXN$")

listado_de_cantidades = { 
    'Tuerca 1/4"':     0,
    'Tuerca 3/8"':     0,
    'Martillo':        0,
    'Tornillo 1/4"':   0,
    'Tornillo 3/8"':   0,
    'Hoja de segueta': 0,
    'Motosierra':      0,
    'Desarmador cruz': 0,
    'Pinzas de corte': 0,
    'Cinta métrica':   0,
    }

while True:
    
    
    objeto = input("\nCódigo del objeto deseado (o escriba 'fin' para terminar): ")    
    if objeto == "fin":
        break
    
    cantidad = input("\nEscriba la cantidad deseada (o escriba 'fin' para terminar): ")
    if cantidad == "fin":
            break
    cantidad = int(cantidad)
    
    nombre_objeto = catalogo[objeto]["nombre"]
    listado_de_cantidades[nombre_objeto] += cantidad

compras = {}

for objeto in listado_de_cantidades:
    cantidad = listado_de_cantidades[objeto]
    if cantidad > 0:
        compras[objeto] = cantidad
        
print(compras)    