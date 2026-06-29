import supermercado

def mostrar_menu():
    print("=" * 40)
    print("SISTEMA GESTION DE SUPERMERCADO.")
    print("=" * 40)
    print("1 - Lista de productos.")
    print("2 - Agregar un producto.")
    print("3 - buscar un producto por su nombre.")
    print("4 - modificar stock.")
    print("5 - eliminar un producto.")
    print("6 - mostrar productos por categorias.")
    print("7 - Mostrar estadisticas. ")
    print("8 - Exportar reporte CSV.")
    print("9 - guardar y salir.")
    print("=" * 40)

def main():
    inventario = supermercado.cargar_datos()
    opcion = ""

    while opcion != "9":
        mostrar_menu()
        opcion = input("seleccione una opcion: ").strip()

        if opcion == "1":
            supermercado.lista_productos(inventario)
        elif opcion == "2":
            inventario = supermercado.agregar_producto(inventario)
        elif opcion == "3":
            supermercado.buscar_producto(inventario)
        elif opcion == "4":
            inventario = supermercado.modificar_stock(inventario)
        elif opcion == "5":
            inventario = supermercado.eliminar_producto(inventario)
        elif opcion == "6":
            supermercado.producto_por_categoria(inventario)
        elif opcion == "7":
            supermercado.mostrar_estadisticas(inventario)
        elif opcion == "8":
            supermercado.exportar_csv(inventario)
        elif opcion == "9":
            supermercado.guardar_datos(inventario)
            print("Cambios guardados en Json.. cerrando sistema..")
        else:
            print("Opcion invalida ingrese una valida")

if __name__ == "__main__":
    main()