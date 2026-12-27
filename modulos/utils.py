from datetime import datetime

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