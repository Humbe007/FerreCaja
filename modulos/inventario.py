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
    
    def recolectar_codigo(invetario_df):
            """ 
    Si recolecta el código correctamente
    returna [stock,nombre_objeto,precio] (list)
    
    Si se le ingresa fin 
    returna ["fin"]
    """
            try:
                codigo = input("\nCódigo del objeto deseado (o escriba 'fin' para terminar): ")    
                if codigo.lower() == "fin":
                    return ["fin"]
                
    #           ----- Recolectando datos del producto -----
                codigo = codigo.upper()
                stock = inventario_df.loc[codigo,"stock"]
                nombre_objeto = inventario_df.loc[codigo,"nombre"]
                precio = inventario_df.loc[codigo,"precio"]            
                    
            except KeyError:            
                raise KeyError("Se coloco un código de producto inexistente.")                    
                
                
            return [stock,nombre_objeto,precio]
    
    def recolectar_cantidad():
        cantidad_añadida = input("Escriba la cantidad deseada (o escriba 'fin' para terminar): ")
            
        if cantidad_añadida.lower() == "fin":   
            return "fin"
            
        cantidad_añadida = int(cantidad_añadida)
        if cantidad_añadida <= 0:
            return 0
        
        return cantidad_añadida

    ventas = pd.DataFrame({"nombre": [], "cantidad": [], "total": []})

    ventas["nombre"] = ventas["nombre"].astype("string")
    ventas["cantidad"] = ventas["cantidad"].astype("int")
    ventas["total"] = ventas["total"].astype("float")
    
    while True:
        
        # Pidiendo datos de la venta a el usuario
        try:        

            lista_de_datos = recolectar_codigo(inventario_df)
            
            if lista_de_datos[0] == "fin":
                break
            
            stock,nombre_objeto,precio = lista_de_datos

        except KeyError:
            print("Se coloco un código de producto inexistente, por favor coloca un código correcto")
            continue
        
        try:
            cantidad_añadida = recolectar_cantidad()
            if cantidad_añadida == "fin":
                break
            if cantidad_añadida == 0:
                print("Por favor, ingresa una cantidad mayor a 0.")
                continue
        
        except ValueError:
            print("Por favor ingresa una cantidad correcta (no se aceptan palabras).")
            continue
            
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
        
        