from validaciones import validar_producto


def registrar_producto(inventario):
    print("\n--- REGISTRAR PRODUCTO ---")

    codigo = input("Ingrese el código: ")

    for producto in inventario:
        if producto["codigo"] == codigo:
            print("Error: el código ya está registrado.")
            return

    nombre = input("Ingrese el nombre: ")

    try:
        precio = float(input("Ingrese el precio: "))
        cantidad = int(input("Ingrese la cantidad disponible: "))
        stock_minimo = int(input("Ingrese el stock mínimo: "))
    except ValueError:
        print("Error: ingrese valores numéricos válidos.")
        return

    producto = {
        "codigo": codigo,
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad,
        "stock_minimo": stock_minimo
    }

    if validar_producto(producto):
        inventario.append(producto)
        print("Producto registrado correctamente.")
    else:
        print("Error: los datos ingresados no son válidos.")


def consultar_inventario(inventario):
    print("\n--- INVENTARIO ---")

    if not inventario:
        print("No existen productos registrados.")
        return

    for producto in inventario:
        print("-------------------------")
        print("Código:", producto["codigo"])
        print("Nombre:", producto["nombre"])
        print("Precio: $", producto["precio"])
        print("Cantidad:", producto["cantidad"])
        print("Stock mínimo:", producto["stock_minimo"])


def buscar_producto(inventario):
    print("\n--- BUSCAR PRODUCTO ---")

    codigo = input("Ingrese el código del producto: ")

    for producto in inventario:
        if producto["codigo"] == codigo:
            print("Código:", producto["codigo"])
            print("Nombre:", producto["nombre"])
            print("Precio: $", producto["precio"])
            print("Cantidad:", producto["cantidad"])
            print("Stock mínimo:", producto["stock_minimo"])
            return

    print("Producto no encontrado.")


def modificar_producto(inventario):
    print("\n--- MODIFICAR PRODUCTO ---")

    codigo = input("Ingrese el código del producto: ")

    for producto in inventario:
        if producto["codigo"] == codigo:
            print("Deje vacío un campo para conservar su valor actual.")

            nombre = input("Nuevo nombre: ")
            precio = input("Nuevo precio: ")
            cantidad = input("Nueva cantidad: ")
            stock_minimo = input("Nuevo stock mínimo: ")

            nuevo_producto = producto.copy()

            try:
                if nombre:
                    nuevo_producto["nombre"] = nombre
                if precio:
                    nuevo_producto["precio"] = float(precio)
                if cantidad:
                    nuevo_producto["cantidad"] = int(cantidad)
                if stock_minimo:
                    nuevo_producto["stock_minimo"] = int(stock_minimo)
            except ValueError:
                print("Error: ingrese valores numéricos válidos.")
                return

            if validar_producto(nuevo_producto):
                producto.update(nuevo_producto)
                print("Producto modificado correctamente.")
            else:
                print("Error: los datos ingresados no son válidos.")
            return

    print("Producto no encontrado.")


def eliminar_producto(inventario):
    print("\n--- ELIMINAR PRODUCTO ---")

    codigo = input("Ingrese el código del producto: ")

    for producto in inventario:
        if producto["codigo"] == codigo:
            print("Producto:", producto["nombre"])

            confirmacion = input("¿Desea eliminarlo? (s/n): ").lower()

            if confirmacion == "s":
                inventario.remove(producto)
                print("Producto eliminado correctamente.")
            else:
                print("Operación cancelada.")
            return

    print("Producto no encontrado.")


def consultar_stock_bajo(inventario):
    print("\n--- PRODUCTOS CON STOCK BAJO ---")

    encontrados = False

    for producto in inventario:
        if producto["cantidad"] <= producto["stock_minimo"]:
            print("-------------------------")
            print("Código:", producto["codigo"])
            print("Nombre:", producto["nombre"])
            print("Cantidad:", producto["cantidad"])
            print("Stock mínimo:", producto["stock_minimo"])
            encontrados = True

    if not encontrados:
        print("No existen productos con stock bajo.")


def generar_reportes(inventario):
    print("\n--- REPORTES DEL INVENTARIO ---")

    total_productos = len(inventario)
    valor_total = 0

    for producto in inventario:
        valor_total += producto["precio"] * producto["cantidad"]

    print("Cantidad de productos registrados:", total_productos)
    print("Valor económico total: $", round(valor_total, 2))