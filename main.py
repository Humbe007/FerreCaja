import modulos.inventario as iv
import modulos.ventas as vn
import modulos.utils  as uti

# Configuración

ruta_productos = "productos.csv"
ruta_ventas = "ventas.csv"
IVA = 0.16

# Recolectando la fecha y hora con formato para ticket para venta.csv 

ticket_time,ventas_time = uti.actual_time()

# ---
csv = iv.leer_csv(ruta_productos)


# Imprimiendo el catálogo al usuario

print ("Catalogo:")
print(csv)

# Pidiendo datos de venta
ventas = iv.imprimir_menu(csv)

# Definiendo importes
subtotal,iva,total = vn.importes(ventas=ventas, IVA = IVA)

# Guardando venta e imprimiendo ticket
vn.guardar_venta(ruta_ventas,ventas_time,total)
uti.imprmir_ticket(ticket_time,ventas,subtotal,iva,total)