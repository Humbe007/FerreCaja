from datetime import datetime

def actual_time():
    """
    Return the time for ticket and sells.
    """
    
    ahora = datetime.now()
    ahora_ticket = ahora.strftime("%d/%m/%Y %I/%M PM")
    ahora_ventas = ahora.strftime("%d-%m-%Y %H:%M")
    
    return ahora_ticket,ahora_ventas