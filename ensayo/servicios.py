"""
MÓDULO DE SERVICIOS DE INVENTARIO
=====================================
Este módulo contiene todas las funciones para operaciones CRUD y estadísticas del inventario.
Las funciones trabajan con una estructura de datos de lista de diccionarios.

Estructura de datos:
- inventario: lista de diccionarios
  [{"nombre": str, "precio": float, "cantidad": int}, ...]
"""


def agregar_producto(inventario, nombre, precio, cantidad):
    """
    Agrega un nuevo producto al inventario o actualiza si ya existe.
    
    Parámetros:
        inventario (list): Lista de diccionarios con productos.
        nombre (str): Nombre del producto a agregar.
        precio (float): Precio unitario del producto.
        cantidad (int): Cantidad disponible del producto.
    
    Retorna:
        bool: True si se agregó correctamente, False si ya existía y se actualizó.
    
    Validaciones:
        - Verifica que precio y cantidad sean positivos.
        - Si el producto existe, actualiza su cantidad y precio.
    """
    
    # Validar que los datos sean válidos (no negativos)
    if precio < 0 or cantidad < 0:
        print("❌ Error: El precio y la cantidad no pueden ser negativos.")
        return False
    
    # Buscar si el producto ya existe en el inventario
    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            # El producto existe: actualizar cantidad y precio
            producto["cantidad"] += cantidad
            producto["precio"] = precio
            print(f"✏️  Producto '{nombre}' actualizado. Nueva cantidad: {producto['cantidad']}")
            return False
    
    # Si no existe, crear un nuevo producto y agregarlo
    nuevo_producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }
    inventario.append(nuevo_producto)
    print(f"✅ Producto '{nombre}' agregado al inventario.")
    return True


def mostrar_inventario(inventario):
    """
    Muestra todos los productos del inventario con formato de tabla.
    
    Parámetros:
        inventario (list): Lista de diccionarios con productos.
    
    Retorna:
        None
    
    Nota:
        Si el inventario está vacío, muestra un mensaje informativo.
    """
    
    # Validar que el inventario no esté vacío
    if not inventario:
        print("\n📭 El inventario está vacío.")
        return
    
    # Imprimir encabezado de tabla con formato
    print("\n" + "="*70)
    print(f"{'NOMBRE':<20} {'PRECIO':<15} {'CANTIDAD':<15} {'SUBTOTAL':<15}")
    print("="*70)
    
    # Iterar sobre cada producto y mostrarlo con formato
    for producto in inventario:
        nombre = producto["nombre"]
        precio = producto["precio"]
        cantidad = producto["cantidad"]
        # Calcular subtotal (precio * cantidad)
        subtotal = precio * cantidad
        
        # Imprimir fila del producto con alineación
        print(f"{nombre:<20} ${precio:<14.2f} {cantidad:<15} ${subtotal:<14.2f}")
    
    # Imprimir línea de separación
    print("="*70 + "\n")


def buscar_producto(inventario, nombre):
    """
    Busca un producto por nombre (búsqueda insensible a mayúsculas).
    
    Parámetros:
        inventario (list): Lista de diccionarios con productos.
        nombre (str): Nombre del producto a buscar.
    
    Retorna:
        dict: Diccionario del producto si se encuentra, None en caso contrario.
    
    Ejemplo:
        producto = buscar_producto(inventario, "Laptop")
        if producto:
            print(f"Encontrado: {producto}")
    """
    
    # Iterar sobre todos los productos
    for producto in inventario:
        # Comparar nombres sin diferenciar mayúsculas/minúsculas
        if producto["nombre"].lower() == nombre.lower():
            return producto
    
    # Retornar None si no se encuentra
    return None


def actualizar_producto(inventario, nombre, nuevo_precio=None, nueva_cantidad=None):
    """
    Actualiza el precio y/o cantidad de un producto existente.
    
    Parámetros:
        inventario (list): Lista de diccionarios con productos.
        nombre (str): Nombre del producto a actualizar.
        nuevo_precio (float, opcional): Nuevo precio del producto.
        nueva_cantidad (int, opcional): Nueva cantidad del producto.
    
    Retorna:
        bool: True si se actualizó correctamente, False si no encontró el producto.
    
    Validaciones:
        - Verifica que nuevo_precio y nueva_cantidad no sean negativos si se proporcionan.
        - Solo actualiza los campos que se proporcionan.
    
    Ejemplo:
        actualizar_producto(inventario, "Laptop", nuevo_precio=1200.00)
    """
    
    # Buscar el producto por nombre
    producto = buscar_producto(inventario, nombre)
    
    # Si el producto no existe, retornar False
    if producto is None:
        print(f"❌ Producto '{nombre}' no encontrado.")
        return False
    
    # Actualizar precio si se proporcionó
    if nuevo_precio is not None:
        # Validar que el precio no sea negativo
        if nuevo_precio < 0:
            print("❌ Error: El precio no puede ser negativo.")
            return False
        producto["precio"] = nuevo_precio
        print(f"✏️  Precio actualizado a ${nuevo_precio:.2f}")
    
    # Actualizar cantidad si se proporcionó
    if nueva_cantidad is not None:
        # Validar que la cantidad no sea negativa
        if nueva_cantidad < 0:
            print("❌ Error: La cantidad no puede ser negativa.")
            return False
        producto["cantidad"] = nueva_cantidad
        print(f"✏️  Cantidad actualizada a {nueva_cantidad}")
    
    # Si al menos uno fue actualizado, mostrar mensaje
    if nuevo_precio is not None or nueva_cantidad is not None:
        print(f"✅ Producto '{nombre}' actualizado correctamente.")
        return True
    
    # Si no se actualizó nada, retornar False
    return False


def eliminar_producto(inventario, nombre):
    """
    Elimina un producto del inventario por nombre.
    
    Parámetros:
        inventario (list): Lista de diccionarios con productos.
        nombre (str): Nombre del producto a eliminar.
    
    Retorna:
        bool: True si se eliminó correctamente, False si no encontró el producto.
    
    Ejemplo:
        if eliminar_producto(inventario, "Mouse"):
            print("Producto eliminado")
    """
    
    # Iterar sobre los productos del inventario
    for i, producto in enumerate(inventario):
        # Comparar nombres sin diferenciar mayúsculas/minúsculas
        if producto["nombre"].lower() == nombre.lower():
            # Guardar el nombre del producto eliminado
            nombre_eliminado = producto["nombre"]
            # Eliminar el producto de la lista usando el índice
            inventario.pop(i)
            print(f"✅ Producto '{nombre_eliminado}' eliminado del inventario.")
            return True
    
    # Si no se encontró, mostrar mensaje
    print(f"❌ Producto '{nombre}' no encontrado.")
    return False


def calcular_estadisticas(inventario):
    """
    Calcula estadísticas generales del inventario.
    
    Parámetros:
        inventario (list): Lista de diccionarios con productos.
    
    Retorna:
        dict: Diccionario con las siguientes estadísticas:
            - "unidades_totales": Suma de todas las cantidades
            - "valor_total": Suma de (precio * cantidad) para todos los productos
            - "producto_mas_caro": Tupla (nombre, precio) del producto más caro
            - "producto_mayor_stock": Tupla (nombre, cantidad) del producto con más stock
            - "cantidad_productos": Número total de productos diferentes
            - "precio_promedio": Precio promedio de los productos
    
    Nota:
        Si el inventario está vacío, retorna estadísticas con valores 0/None.
    
    Ejemplo:
        stats = calcular_estadisticas(inventario)
        print(f"Valor total: ${stats['valor_total']:.2f}")
    """
    
    # Si el inventario está vacío, retornar estadísticas vacías
    if not inventario:
        return {
            "unidades_totales": 0,
            "valor_total": 0.0,
            "producto_mas_caro": None,
            "producto_mayor_stock": None,
            "cantidad_productos": 0,
            "precio_promedio": 0.0
        }
    
    # Calcular unidades totales: suma de todas las cantidades
    unidades_totales = sum(producto["cantidad"] for producto in inventario)
    
    # Calcular valor total: suma de (precio * cantidad) para cada producto
    # Usando una expresión generadora dentro de sum()
    valor_total = sum(producto["precio"] * producto["cantidad"] for producto in inventario)
    
    # Encontrar producto más caro: máximo por precio
    # max() retorna el diccionario, accedemos a nombre y precio
    producto_mas_caro_dict = max(inventario, key=lambda p: p["precio"])
    producto_mas_caro = (producto_mas_caro_dict["nombre"], producto_mas_caro_dict["precio"])
    
    # Encontrar producto con mayor stock: máximo por cantidad
    # Similar al anterior pero comparando cantidad
    producto_mayor_stock_dict = max(inventario, key=lambda p: p["cantidad"])
    producto_mayor_stock = (producto_mayor_stock_dict["nombre"], producto_mayor_stock_dict["cantidad"])
    
    # Cantidad de productos diferentes en el inventario
    cantidad_productos = len(inventario)
    
    # Precio promedio: suma de precios / cantidad de productos
    precio_promedio = sum(producto["precio"] for producto in inventario) / cantidad_productos
    
    # Retornar todas las estadísticas en un diccionario
    return {
        "unidades_totales": unidades_totales,
        "valor_total": valor_total,
        "producto_mas_caro": producto_mas_caro,
        "producto_mayor_stock": producto_mayor_stock,
        "cantidad_productos": cantidad_productos,
        "precio_promedio": precio_promedio
    }


def mostrar_estadisticas(inventario):
    """
    Muestra las estadísticas del inventario de forma legible y formateada.
    
    Parámetros:
        inventario (list): Lista de diccionarios con productos.
    
    Retorna:
        None
    
    Nota:
        Usa la función calcular_estadisticas() internamente.
    """
    
    # Obtener las estadísticas del inventario
    stats = calcular_estadisticas(inventario)
    
    # Si el inventario está vacío, mostrar mensaje
    if stats["cantidad_productos"] == 0:
        print("\n📭 No hay productos en el inventario para calcular estadísticas.")
        return
    
    # Imprimir encabezado
    print("\n" + "="*70)
    print("📊 ESTADÍSTICAS DEL INVENTARIO")
    print("="*70)
    
    # Mostrar cantidad de productos
    print(f"\n📦 Cantidad de productos diferentes: {stats['cantidad_productos']}")
    
    # Mostrar unidades totales
    print(f"📊 Unidades totales en stock: {stats['unidades_totales']} unidades")
    
    # Mostrar valor total del inventario
    print(f"💰 Valor total del inventario: ${stats['valor_total']:.2f}")
    
    # Mostrar precio promedio
    print(f"📈 Precio promedio por producto: ${stats['precio_promedio']:.2f}")
    
    # Mostrar producto más caro
    producto_caro, precio_caro = stats["producto_mas_caro"]
    print(f"💎 Producto más caro: {producto_caro} (${precio_caro:.2f})")
    
    # Mostrar producto con mayor stock
    producto_stock, cantidad_stock = stats["producto_mayor_stock"]
    print(f"📈 Producto con mayor stock: {producto_stock} ({cantidad_stock} unidades)")
    
    # Imprimir línea de separación
    print("\n" + "="*70 + "\n")
