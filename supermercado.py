import json

ARCHIVO_JSON = "productos.json"
ARCHIVO_CSV = "reporte_productos.csv"

def pedir_enteros(mensaje):
    while True:
        valor = input(mensaje)
        if valor.isdigit():
            return int(valor)
        print("Error: ingrese un numero valido")

def pedir_precio(mensaje):
    while True:
        valor = input(mensaje)
        es_valido = True
        cantidad_puntos = 0
        cantidad_numeros = 0

        if valor == "":
            es_valido = False
        else:
            for letra in valor:
                if letra == ".": 
                    cantidad_puntos += 1
                elif letra >= "0" and letra <= "9":
                    cantidad_numeros += 1
                else:
                    es_valido = False
                    

        if es_valido == True and cantidad_puntos <= 1 and cantidad_numeros > 0:
            return float(valor)
        else:
            print("Error: Ingrese un precio valido y positivo.")

def cargar_datos():
    try:

        with open(ARCHIVO_JSON, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return [
            {"id": 1, "nombre": "Leche Entera", "categoria": "Lácteos", "precio": 1850.0, "stock": 25},
            {"id": 2, "nombre": "Arroz Largo Fino", "categoria": "Almacén", "precio": 2400.0, "stock": 18},
            {"id": 3, "nombre": "Gaseosa Cola 2.25L", "categoria": "Bebidas", "precio": 3200.0, "stock": 12}
        ]

def guardar_datos(lista_productos):
    try:

        with open(ARCHIVO_JSON, "w", encoding="utf-8") as archivo:
            json.dump(lista_productos, archivo, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"Error al guardar los datos: {e}")

def exportar_csv(lista_productos):
    try:
        with open(ARCHIVO_CSV, "w", encoding="utf-8") as archivo:
            archivo.write("id,nombre,categoria,precio,stock\n")
            for p in lista_productos:
                archivo.write(f"{p['id']},{p['nombre']},{p['categoria']},{p['precio']},{p['stock']}\n")
            print(f"Exito: reporte exportado a {ARCHIVO_CSV}")
    except Exception as e:
        print(f"Error al exportar el archivo csv: {e}")

def lista_productos(lista_productos):
    if len(lista_productos) <= 0:
        print("Inventario vacio.")
        return
        
    print("\nInventario de productos:")
    for p in lista_productos:
        print(f"ID : {p['id']} | {p['nombre']} | Categoria: {p['categoria']} | precio : ${p['precio']}  | stock: {p['stock']} ")

def agregar_producto(lista_productos):
    if len(lista_productos) > 0:
        max_id = max(p["id"] for p in lista_productos)
    else:
        max_id = 0

    nuevo_id = max_id + 1
    nombre = input("Ingrese el nombre del producto: ").strip().title()
    categoria = input("Ingrese la categoria: ").strip().capitalize()
    precio = pedir_precio("Ingrese el precio: $")
    stock = pedir_enteros("Ingrese el stock inicial: ")
    
    nuevo_producto = {
        "id": nuevo_id,
        "nombre": nombre,
        "categoria": categoria,
        "precio": precio,
        "stock": stock
    }
    lista_productos.append(nuevo_producto)
    print(f"Producto {nombre} agregado exitosamente.")
    return lista_productos

def buscar_producto(lista_productos):
    buscado = input("Ingrese el nombre del producto que queres buscar: ").lower()
    encontrado = False

    for p in lista_productos:
        if buscado in p["nombre"].lower():
            print(f"ENCONTRADO -> ID : {p['id']} | {p['nombre']} | Categoria: {p['categoria']} | precio : ${p['precio']}  | stock: {p['stock']} ")
            encontrado = True
            
    if encontrado == False:
        print("No se encontro ningun producto con ese nombre... ")

def modificar_stock(lista_productos):
    id_buscado = pedir_enteros("Ingrese el ID del Producto a modificar: ")

    for p in lista_productos:
        if p["id"] == id_buscado:
            print(f"El producto que buscaste: {p['nombre']} | Stock Actual: {p['stock']}")
            p["stock"] = pedir_enteros("Ingrese la nueva cantidad de stock: ")
            print("Stock actualizado correctamente.")
            return lista_productos
            
    print("ERROR: producto con ID inexistente")
    return lista_productos

def eliminar_producto(lista_productos):
    id_baja = pedir_enteros("Ingrese el ID del producto a eliminar: ")
    
    for p in lista_productos:
        if p["id"] == id_baja:
            lista_productos.remove(p)
            print(f"Producto {p['nombre']} eliminado del sistema")
            return lista_productos
            
    print("ERROR: el producto no existe.")
    return lista_productos

def producto_por_categoria(lista_productos):
    if not lista_productos:
        print("Categoria sin productos registrados")
        return
        
    dicc_categorias = {}
    for p in lista_productos:
        cat = p["categoria"]
        if cat not in dicc_categorias:
            dicc_categorias[cat] = []
        dicc_categorias[cat].append(p)

    for categorias, productos in dicc_categorias.items():
        print(f"\nCategoria: {categorias}")
        for p in productos:
            print(f" - {p['nombre']} | (Stock: {p['stock']} | precio: ${p['precio']})")

def mostrar_estadisticas(lista_productos):
    if not lista_productos:
        print("No hay datos para calcular estadisticas.")
        return
        
    total_productos = len(lista_productos)
    stock_total = sum(p["stock"] for p in lista_productos)
    valor_inventario = sum(p["precio"] * p["stock"] for p in lista_productos)

    mas_caro = lista_productos[0]
    mas_barato = lista_productos[0]

    for p in lista_productos:
        if p["precio"] > mas_caro["precio"]:
            mas_caro = p
        if p["precio"] < mas_barato["precio"]:
            mas_barato = p
    
    print("\n === ESTADISTICAS SUPERMERCADO === ")
    print(f"Cantidad de articulos distintos: {total_productos}")
    print(f"Total de unidades en stock: {stock_total}")
    print(f"Valorizacion total del inventario: ${valor_inventario:.2f}")
    print(f"Producto mas caro: {mas_caro['nombre']} (${mas_caro['precio']})")
    print(f"Producto mas barato: {mas_barato['nombre']} (${mas_barato['precio']})")