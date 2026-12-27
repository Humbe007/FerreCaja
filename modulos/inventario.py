import pandas as pd

def leer_csv(ruta_productos):
    csv = pd.read_csv(ruta_productos,index_col="codigo")
    return csv

def imprimir_menu(inventario_df):
    """
    Pide los objetos a comprar y registra en un dataframe:
    nombre(del objeto), cantidad, total
    
    return a df = {"nombre": [], "cantidad": [], "total": []}
    """
    
    ventas = pd.DataFrame({"nombre": [], "cantidad": [], "total": []})

    ventas["nombre"] = ventas["nombre"].astype("string")
    ventas["cantidad"] = ventas["cantidad"].astype("int")
    ventas["total"] = ventas["total"].astype("float")
    
    while True:
        
        # Pidiendo datos de la venta a el usuario
        codigo = input("\nCódigo del objeto deseado (o escriba 'fin' para terminar): ")    
        if codigo == "fin":
            break
        
        cantidad_añadida = input("Escriba la cantidad deseada (o escriba 'fin' para terminar): ")
        if cantidad_añadida == "fin":   
            break
        
        cantidad_añadida = int(cantidad_añadida)
        if cantidad_añadida == 0:
                    continue
                
        # --- Recolectando datos del producto---
        
        stock = inventario_df.loc[codigo,"stock"]
        nombre_objeto = inventario_df.loc[codigo,"nombre"]
        precio = inventario_df.loc[codigo,"precio"]
        
        ## --- Verificación de stock existente ---
        
        if (ventas["nombre"] == nombre_objeto).any():
            cant_total =  cantidad_añadida + ventas.loc[nombre_objeto,"cantidad"]
            cant_actual =    ventas.loc[nombre_objeto,"cantidad"]
        else:
            cant_total = cant_actual = cantidad_añadida
        
        if cant_total>stock:
            print(f"Stock insuficiente, quedan {stock-cant_actual}")
            continue
        
        
        ## --- Registro de la venta ---
        total = cant_total *precio
        venta = pd.DataFrame([{"nombre": nombre_objeto, "cantidad":cant_total, "total": total }])
        ventas = pd.concat([ventas,venta],ignore_index=True)
        
    
    return ventas
        
        