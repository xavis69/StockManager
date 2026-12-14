from inventario import (
    registrar_producto,
    consultar_inventario,
    buscar_producto,
    modificar_producto,
    eliminar_producto,
    consultar_stock_bajo,
    generar_reportes
)

from almacenamiento import cargar_inventario, guardar_inventario


def menu_principal():
    print("\n========== STOCKMANAGER ==========")
    print("1. Registrar producto")
    print("2. Consultar inventario")
    print("3. Buscar producto")
    print("4. Modificar producto")
    print("5. Eliminar producto")
    print("6. Consultar productos con stock bajo")
    print("7. Generar reportes")
    print("8. Salir")
    print("==================================")


def main():
    inventario = cargar_inventario()

    while True:
        menu_principal()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_producto(inventario)

        elif opcion == "2":
            consultar_inventario(inventario)

        elif opcion == "3":
            buscar_producto(inventario)

        elif opcion == "4":
            modificar_producto(inventario)

        elif opcion == "5":
            eliminar_producto(inventario)

        elif opcion == "6":
            consultar_stock_bajo(inventario)

        elif opcion == "7":
            generar_reportes(inventario)

        elif opcion == "8":
            guardar_inventario(inventario)
            print("Gracias por utilizar StockManager.")
            break

        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()