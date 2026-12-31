from datetime import datetime
from rich.table import Table
from rich.console import Console
def actual_time():
    """
    Return the time for ticket and sells.
    """
    
    ahora = datetime.now()
    ahora_ticket = ahora.strftime("%d/%m/%Y %I/%M PM")
    ahora_ventas = ahora.strftime("%d-%m-%Y %H:%M")
    
    return ahora_ticket,ahora_ventas

def imprmir_ticket(ticket_time,ventas,subtotal,iva,total):
    
    ticket = f"""

    === Ticket - FerreTodo ===
Time:\t{ticket_time}

        === Productos ===
    {ventas}
    --------------------------
        Subtotal = ${subtotal}
        IVA = ${iva}
        Total = ${total}
    """
    print(ticket)
    
def generar_tabla(csv_datos):
    consola = Console()
    inventario_tabla = Table(title="Inventario")
    inventario_tabla.add_column("Código")
    inventario_tabla.add_column("Modelo")
    inventario_tabla.add_column("Precio")
    inventario_tabla.add_column("Stock")
        
    for codigo,fila in csv_datos.iterrows():
        codigo = codigo
        nombre = fila["nombre"]        
        precio = fila["precio"]
        stock = fila["stock"]
        inventario_tabla.add_row(codigo,nombre,str(precio),str(stock))
    
    consola.print(inventario_tabla)