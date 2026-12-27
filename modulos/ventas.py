import pandas as pd
from pathlib import Path

def guardar_venta(ruta_archivo_ventas,fecha,total):

    ruta = Path(ruta_archivo_ventas)
    
    if not ruta.exists():
        df = pd.DataFrame({"folio" : [], "fecha" : [], "total" : []})
        df.to_csv(ruta_archivo_ventas,index=False)
    
    df = pd.read_csv(ruta_archivo_ventas)
    folio = len(df) + 1
    
    linea_nueva = [{"folio" : folio,  "fecha" : fecha, "total" : total}]    
    
    ventas_df = pd.DataFrame(linea_nueva)
    
    ventas_df.to_csv(ruta_archivo_ventas,mode="a",header=False,index=False)
    
 
def importes(ventas,IVA):
    """
    return subtotal,iva,total
    """
    
    subtotal = round(ventas["total"].sum(),2)
    iva = round(subtotal*IVA,2)
    total = round(subtotal + iva,2)
    
    return subtotal,iva,total
