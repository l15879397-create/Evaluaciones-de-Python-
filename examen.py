#--------------------------------------------------------
#SISTEMA BASICO PARA CAFETERIA SENA - YAMBORO
#AUTOR:LUIS MIGUEL MELO MUÑOZ
#--------------------------------------------------------
#lista donde se almacenan los productos 

productos =[]

#Variables globales

total_ventas= 0

cantidad_ventas= 0

# ======================================================================
# FUNCION PARA MOSTRAR PRODUCTOS
# ======================================================================
def registrar_productos():
    
    print("\n--- REGISTRO DE PRODUCTOS ---")

    codigo = input("ingrese el codigo del producto:")
    nombre = input("ingrese el nombre del producto:")
    precio = float(input("ingrese el precio del producto:"))
    cantidad = int(input("ingrese la cantidad del producto:"))

    # Tulpa del producto
    producto = (codigo, nombre, precio, cantidad)

    #Agregar a la lista 
    productos.append(producto)

    print("preoducto registrado correctamente./n")



# ======================================================================
# FUNCION PARA MOSTRAR PRODUCTOS 
# ======================================================================
def mostrar_productos():
    
    print("\n--- LISTA DE PRODUCTOS ---")
    
    if len(productos) == 0:
        print("No hay productos registrados.")
    else:
        
        for producto in productos:
            
            print("------------------------------")
            print("Codigo:", producto[0])
            print("Nombre:", producto[1])
            print("Precio: $", producto[2])
            print("Stock:", producto[3])
            
    print()

# ======================================================================
# FUNCION PARA REALIZAR VENTAS
# ======================================================================
def realizar_venta():

    global total_ventas
    global cantidad_ventas

    print("/n---REALIZAR VENTA---")

    codigo_buscar =input("Ingrese el codigo del producto: ")
    encontrado = False

    #Recorrer el producto 
    for i in range(len(productos)):
        
        producto = productos[i]
        
        if producto[0] == codigo_buscar:
            
            encontrado = True
            
            print("Producto encontrado:", producto[1])
            
            cantidad_compra = int(input("Cantidad a comprar: "))
            
            stock = producto[3]
            
            # Validar stock
            if cantidad_compra <= stock:
                
                subtotal = producto[2] * cantidad_compra
                iva = subtotal * 0.19
                total = subtotal + iva
                
                nuevo_stock = stock - cantidad_compra
                
                # Actualizar producto
                productos[i] = (
                    producto[0],
                    producto[1],
                    producto[2],
                    nuevo_stock
                )
                total_ventas += total
                cantidad_ventas += 1

                print("\n======= FACTURA =======")
                print("Producto:", producto[1])
                print("Cantidad:", cantidad_compra)
                print("Subtotal: $", subtotal)
                print("IVA: $", round(iva, 2))
                print("TOTAL: $", round(total, 2))
                print("========================\n")
        
        else:
             print("No hay suficiente stock.")

    if encontrado == False:
       print("Producto no encontrado.")


# ======================================================================
# FUNCION PARA BUSCAR PRODUCTOS
# ======================================================================
def buscar_producto():

    print("/n---BUSACR PRODUCTOS---")

    nombre_buscar=input("Ingrese el nombre del codigo: ")

    encontrado = False

    for producto in productos:

        if (nombre_buscar.lower() == producto[1].lower() or nombre_buscar == producto[0]):

             print("/producto encontrado")
             print("codigo:", producto[0])
             print("nombre:",producto[1])
             print("precio:",producto[2])
             print("stock:",producto[3])

             encontrado = True 

    if encontrado == False:

        print("produto no encontrado.")

    print()

# ======================================================================
# FUNCION PARA MOSTRAR REPORTE
# ======================================================================
def reporte_diario():
    
    print("\n--- REPORTE DIARIO ---")
    
    print("Cantidad de ventas:", cantidad_ventas)
    print("Total vendido: $", round(total_ventas, 2))
    
    if cantidad_ventas > 0:
        
        promedio = total_ventas/ cantidad_ventas
        
        print("Promedio por venta: $", round(promedio, 2))
        
    else:
        print("No hay ventas registradas.")
        
    print()


# ======================================================================
# MENU PRINCIPAL
# ======================================================================
opcion = 0

while opcion != 6:
    
    print("=====================================")
    print(" SISTEMA CAFETERIA SENA YAMBORO ")
    print("=====================================")
    print("1. Registrar producto")
    print("2. Mostrar productos")
    print("3. Realizar venta")
    print("4. Buscar producto")
    print("5. Reporte diario")
    print("6. Salir")
    print("=====================================")
    
    opcion = int(input("Seleccione una opcion: "))
    
    if opcion == 1:
        registrar_productos()
        
    elif opcion == 2:
        mostrar_productos()

    elif opcion ==3:
        realizar_venta()
    
    elif opcion ==4:
        buscar_producto()
    
    elif opcion ==5:
        reporte_diario()
    
    elif opcion ==6:
        print("Saliendo del sistema...")
    
    else: 
        print("opcion invalida")