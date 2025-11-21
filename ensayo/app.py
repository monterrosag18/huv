"""
SISTEMA DE GESTIÓN DE INVENTARIO AVANZADO
==========================================
Aplicación principal con menú interactivo para CRUD de inventario,
estadísticas y persistencia en archivos CSV.

Autor: Sistema de Inventario
Fecha: 2025
"""

# Importar módulos personalizados
import servicios  # Funciones CRUD y estadísticas
import archivos   # Funciones de persistencia (CSV)
import os         # Para limpiar pantalla
import sys        # Para manejo de salida

# Variable global para almacenar el inventario en memoria
# Estructura: lista de diccionarios con claves: nombre, precio, cantidad
inventario = []


def limpiar_pantalla():
    """
    Limpia la pantalla de la consola.
    
    - En Linux/Mac: usa comando 'clear'
    - En Windows: usa comando 'cls'
    """
    # Usar comando adecuado según el sistema operativo
    comando = 'clear' if os.name == 'posix' else 'cls'
    os.system(comando)


def mostrar_menu():
    """
    Muestra el menú principal con todas las opciones disponibles.
    
    Retorna:
        None
    """
    print("\n" + "="*70)
    print("🏪 SISTEMA DE GESTIÓN DE INVENTARIO AVANZADO")
    print("="*70)
    print("\n📋 OPCIONES DE MENÚ:\n")
    print("  1️⃣  - Agregar producto")
    print("  2️⃣  - Mostrar inventario")
    print("  3️⃣  - Buscar producto")
    print("  4️⃣  - Actualizar producto")
    print("  5️⃣  - Eliminar producto")
    print("  6️⃣  - Ver estadísticas")
    print("  7️⃣  - Guardar inventario en CSV")
    print("  8️⃣  - Cargar inventario desde CSV")
    print("  9️⃣  - Salir")
    print("\n" + "="*70)


def validar_opcion(entrada, minimo, maximo):
    """
    Valida que la entrada sea un número dentro del rango especificado.
    
    Parámetros:
        entrada (str): Entrada del usuario a validar.
        minimo (int): Opción mínima válida.
        maximo (int): Opción máxima válida.
    
    Retorna:
        int: El número validado, o -1 si es inválido.
    
    Ejemplo:
        opcion = validar_opcion(input(), 1, 9)
    """
    try:
        # Intentar convertir la entrada a entero
        numero = int(entrada)
        
        # Validar que esté dentro del rango
        if minimo <= numero <= maximo:
            return numero
        else:
            print(f"❌ Por favor, ingrese un número entre {minimo} y {maximo}.")
            return -1
    except ValueError:
        # Si la conversión falla, mostrar error
        print("❌ Entrada inválida. Por favor, ingrese un número válido.")
        return -1


def validar_numero_positivo(entrada, es_entero=False):
    """
    Valida que la entrada sea un número positivo.
    
    Parámetros:
        entrada (str): Entrada del usuario a validar.
        es_entero (bool): Si True, valida como int; si False, como float.
    
    Retorna:
        float/int: El número validado, o None si es inválido.
    """
    try:
        # Convertir según el tipo requerido
        if es_entero:
            numero = int(entrada)
        else:
            numero = float(entrada)
        
        # Validar que sea positivo
        if numero < 0:
            print("❌ El número no puede ser negativo.")
            return None
        
        return numero
    except ValueError:
        print("❌ Entrada inválida. Por favor, ingrese un número válido.")
        return None


def opcion_agregar():
    """
    Opción del menú: Agregar un nuevo producto al inventario.
    
    Solicita al usuario:
    - Nombre del producto
    - Precio unitario (float)
    - Cantidad disponible (int)
    
    Valida todas las entradas antes de agregar.
    """
    print("\n📝 AGREGAR NUEVO PRODUCTO")
    print("-" * 70)
    
    # Solicitar nombre del producto
    nombre = input("Ingrese el nombre del producto: ").strip()
    
    # Validar que el nombre no esté vacío
    if not nombre:
        print("❌ El nombre del producto no puede estar vacío.")
        return
    
    # Solicitar precio del producto
    while True:
        precio_entrada = input("Ingrese el precio unitario ($): ").strip()
        precio = validar_numero_positivo(precio_entrada, es_entero=False)
        if precio is not None:
            break
    
    # Solicitar cantidad disponible
    while True:
        cantidad_entrada = input("Ingrese la cantidad disponible: ").strip()
        cantidad = validar_numero_positivo(cantidad_entrada, es_entero=True)
        if cantidad is not None:
            # Convertir a int después de validar
            cantidad = int(cantidad)
            break
    
    # Agregar el producto al inventario usando el módulo servicios
    servicios.agregar_producto(inventario, nombre, precio, cantidad)


def opcion_mostrar():
    """
    Opción del menú: Mostrar todos los productos del inventario.
    
    Muestra una tabla formateada con todos los productos,
    incluyendo nombre, precio, cantidad y subtotal.
    """
    print("\n📊 VER INVENTARIO COMPLETO")
    print("-" * 70)
    
    # Mostrar el inventario usando el módulo servicios
    servicios.mostrar_inventario(inventario)


def opcion_buscar():
    """
    Opción del menú: Buscar un producto por nombre.
    
    Solicita el nombre del producto y muestra sus detalles si existe.
    """
    print("\n🔍 BUSCAR PRODUCTO")
    print("-" * 70)
    
    # Solicitar nombre del producto a buscar
    nombre = input("Ingrese el nombre del producto a buscar: ").strip()
    
    # Validar que el nombre no esté vacío
    if not nombre:
        print("❌ El nombre del producto no puede estar vacío.")
        return
    
    # Buscar el producto usando el módulo servicios
    producto = servicios.buscar_producto(inventario, nombre)
    
    # Si se encontró, mostrar sus detalles
    if producto:
        print(f"\n✅ Producto encontrado:")
        print(f"   Nombre: {producto['nombre']}")
        print(f"   Precio: ${producto['precio']:.2f}")
        print(f"   Cantidad: {producto['cantidad']} unidades")
        print(f"   Subtotal: ${producto['precio'] * producto['cantidad']:.2f}\n")
    else:
        print(f"❌ Producto '{nombre}' no encontrado en el inventario.\n")


def opcion_actualizar():
    """
    Opción del menú: Actualizar precio y/o cantidad de un producto.
    
    Permite actualizar:
    - Solo el precio
    - Solo la cantidad
    - Ambos
    """
    print("\n✏️  ACTUALIZAR PRODUCTO")
    print("-" * 70)
    
    # Solicitar nombre del producto a actualizar
    nombre = input("Ingrese el nombre del producto a actualizar: ").strip()
    
    # Validar que el nombre no esté vacío
    if not nombre:
        print("❌ El nombre del producto no puede estar vacío.")
        return
    
    # Verificar que el producto exista
    if not servicios.buscar_producto(inventario, nombre):
        print(f"❌ Producto '{nombre}' no encontrado.\n")
        return
    
    # Opciones para actualizar
    print("\n¿Qué desea actualizar?")
    print("  1 - Actualizar solo precio")
    print("  2 - Actualizar solo cantidad")
    print("  3 - Actualizar ambos")
    
    # Solicitar opción de actualización
    while True:
        opcion_actualizacion = input("Seleccione opción (1-3): ").strip()
        opcion_actualizacion = validar_opcion(opcion_actualizacion, 1, 3)
        if opcion_actualizacion != -1:
            break
    
    # Variables para almacenar los nuevos valores
    nuevo_precio = None
    nueva_cantidad = None
    
    # Opción 1 o 3: Actualizar precio
    if opcion_actualizacion in [1, 3]:
        while True:
            precio_entrada = input("Ingrese el nuevo precio ($): ").strip()
            nuevo_precio = validar_numero_positivo(precio_entrada, es_entero=False)
            if nuevo_precio is not None:
                break
    
    # Opción 2 o 3: Actualizar cantidad
    if opcion_actualizacion in [2, 3]:
        while True:
            cantidad_entrada = input("Ingrese la nueva cantidad: ").strip()
            nueva_cantidad = validar_numero_positivo(cantidad_entrada, es_entero=True)
            if nueva_cantidad is not None:
                nueva_cantidad = int(nueva_cantidad)
                break
    
    # Actualizar el producto usando el módulo servicios
    servicios.actualizar_producto(inventario, nombre, nuevo_precio, nueva_cantidad)


def opcion_eliminar():
    """
    Opción del menú: Eliminar un producto del inventario.
    
    Solicita confirmación antes de eliminar.
    """
    print("\n🗑️  ELIMINAR PRODUCTO")
    print("-" * 70)
    
    # Solicitar nombre del producto a eliminar
    nombre = input("Ingrese el nombre del producto a eliminar: ").strip()
    
    # Validar que el nombre no esté vacío
    if not nombre:
        print("❌ El nombre del producto no puede estar vacío.")
        return
    
    # Verificar que el producto exista antes de pedir confirmación
    if not servicios.buscar_producto(inventario, nombre):
        print(f"❌ Producto '{nombre}' no encontrado.\n")
        return
    
    # Pedir confirmación antes de eliminar
    confirmacion = input(f"¿Está seguro que desea eliminar '{nombre}'? (S/N): ").strip().upper()
    
    # Si el usuario confirma, eliminar el producto
    if confirmacion == 'S':
        servicios.eliminar_producto(inventario, nombre)
    else:
        print("❌ Operación cancelada.\n")


def opcion_estadisticas():
    """
    Opción del menú: Ver estadísticas del inventario.
    
    Muestra:
    - Cantidad total de productos diferentes
    - Unidades totales en stock
    - Valor total del inventario
    - Precio promedio
    - Producto más caro
    - Producto con mayor stock
    """
    print("\n📊 ESTADÍSTICAS DEL INVENTARIO")
    print("-" * 70)
    
    # Mostrar estadísticas usando el módulo servicios
    servicios.mostrar_estadisticas(inventario)


def opcion_guardar_csv():
    """
    Opción del menú: Guardar el inventario en un archivo CSV.
    
    Solicita la ruta del archivo y maneja errores de escritura.
    Valida que el inventario no esté vacío.
    """
    print("\n💾 GUARDAR INVENTARIO EN CSV")
    print("-" * 70)
    
    # Solicitar la ruta del archivo
    ruta = input("Ingrese la ruta del archivo CSV (ej: inventario.csv): ").strip()
    
    # Validar que la ruta no esté vacía
    if not ruta:
        print("❌ La ruta del archivo no puede estar vacía.")
        return
    
    # Guardar el inventario usando el módulo archivos
    archivos.guardar_csv(inventario, ruta, incluir_header=True)


def opcion_cargar_csv():
    """
    Opción del menú: Cargar el inventario desde un archivo CSV.
    
    Maneja:
    - Búsqueda del archivo
    - Validación de formato CSV
    - Validación de datos (no negativos, tipos correctos)
    - Decisión de sobrescribir o fusionar
    - Informe de filas inválidas
    """
    print("\n📂 CARGAR INVENTARIO DESDE CSV")
    print("-" * 70)
    
    # Solicitar la ruta del archivo
    ruta = input("Ingrese la ruta del archivo CSV: ").strip()
    
    # Validar que la ruta no esté vacía
    if not ruta:
        print("❌ La ruta del archivo no puede estar vacía.")
        return
    
    # Cargar el CSV usando el módulo archivos
    productos_cargados, contador_errores = archivos.cargar_csv(ruta)
    
    # Si no se cargó nada válido, terminar
    if not productos_cargados:
        print("❌ No se pudieron cargar productos válidos del archivo.")
        return
    
    # Preguntar al usuario si desea sobrescribir o fusionar
    print("\n¿Qué desea hacer?")
    print("  S - Sobrescribir el inventario actual")
    print("  N - Fusionar con el inventario actual")
    
    # Solicitar opción
    accion = input("Seleccione opción (S/N): ").strip().upper()
    
    # Procesar según la opción del usuario
    if accion == 'S':
        # Reemplazar inventario completamente
        inventario.clear()
        inventario.extend(productos_cargados)
        print(f"✅ Inventario sobrescrito con {len(productos_cargados)} productos.")
    
    elif accion == 'N':
        # Fusionar con el inventario actual
        if not inventario:
            # Si no hay inventario actual, simplemente agregar
            inventario.extend(productos_cargados)
            print(f"✅ {len(productos_cargados)} productos agregados al inventario.")
        else:
            # Fusionar usando política de actualización (suma cantidad, actualiza precio)
            inv_fusionado, nuevos, actualizados = archivos.fusionar_inventarios(
                inventario, productos_cargados, politica='actualizar'
            )
            inventario.clear()
            inventario.extend(inv_fusionado)
            
            # Mostrar resumen de la fusión
            print(f"\n✅ Fusión completada:")
            print(f"   - {nuevos} producto(s) nuevo(s) agregado(s)")
            print(f"   - {actualizados} producto(s) actualizado(s)")
            print(f"   - Total en inventario: {len(inventario)} productos")
    
    else:
        print("❌ Opción inválida. Operación cancelada.\n")


def opcion_salir():
    """
    Opción del menú: Salir del programa.
    
    Pregunta si desea guardar antes de salir.
    """
    print("\n👋 SALIR DEL PROGRAMA")
    print("-" * 70)
    
    # Preguntar si desea guardar antes de salir
    if inventario:
        guardar = input("¿Desea guardar el inventario antes de salir? (S/N): ").strip().upper()
        
        if guardar == 'S':
            # Solicitar ruta para guardar
            ruta = input("Ingrese la ruta del archivo CSV: ").strip()
            if ruta:
                archivos.guardar_csv(inventario, ruta)
    
    # Mostrar mensaje de despedida
    print("\n✅ ¡Gracias por usar el Sistema de Gestión de Inventario!")
    print("   ¡Hasta luego! 👋\n")
    
    # Terminar el programa
    sys.exit(0)


def main():
    """
    Función principal que ejecuta el bucle del menú.
    
    Maneja:
    - Mostrar el menú
    - Validar entrada del usuario
    - Ejecutar la opción seleccionada
    - Manejar errores inesperados
    - Mantener el programa activo hasta que el usuario seleccione salir
    """
    
    # Mostrar mensaje de bienvenida
    print("\n" + "="*70)
    print("🎉 BIENVENIDO AL SISTEMA DE GESTIÓN DE INVENTARIO")
    print("="*70)
    print("\nEste sistema le permite:")
    print("  ✓ Gestionar un inventario de productos (CRUD)")
    print("  ✓ Ver estadísticas del negocio")
    print("  ✓ Guardar y cargar inventarios desde archivos CSV")
    print("  ✓ Fusionar o sobrescribir inventarios")
    print("\n" + "="*70 + "\n")
    
    # Bucle principal del menú (se ejecuta hasta que el usuario seleccione salir)
    while True:
        try:
            # Mostrar el menú
            mostrar_menu()
            
            # Solicitar opción al usuario
            entrada_opcion = input("Seleccione una opción (1-9): ").strip()
            
            # Validar que la opción sea numérica y esté en el rango válido
            opcion = validar_opcion(entrada_opcion, 1, 9)
            
            # Si la validación falló, volver al menú
            if opcion == -1:
                input("Presione ENTER para continuar...")
                continue
            
            # Ejecutar la opción seleccionada según el número ingresado
            if opcion == 1:
                # Opción 1: Agregar producto
                opcion_agregar()
            
            elif opcion == 2:
                # Opción 2: Mostrar inventario
                opcion_mostrar()
            
            elif opcion == 3:
                # Opción 3: Buscar producto
                opcion_buscar()
            
            elif opcion == 4:
                # Opción 4: Actualizar producto
                opcion_actualizar()
            
            elif opcion == 5:
                # Opción 5: Eliminar producto
                opcion_eliminar()
            
            elif opcion == 6:
                # Opción 6: Ver estadísticas
                opcion_estadisticas()
            
            elif opcion == 7:
                # Opción 7: Guardar CSV
                opcion_guardar_csv()
            
            elif opcion == 8:
                # Opción 8: Cargar CSV
                opcion_cargar_csv()
            
            elif opcion == 9:
                # Opción 9: Salir del programa
                opcion_salir()
            
            # Presionar ENTER para volver al menú (excepto al salir)
            input("\nPresione ENTER para continuar...")
        
        except KeyboardInterrupt:
            # Manejar Ctrl+C
            print("\n\n❌ Programa interrumpido por el usuario.")
            print("✅ ¡Hasta luego! 👋\n")
            break
        
        except Exception as e:
            # Manejar cualquier error inesperado
            print(f"\n❌ Error inesperado: {e}")
            print("   Por favor, intente de nuevo o contacte al administrador.")
            input("Presione ENTER para continuar...")


# Punto de entrada del programa
if __name__ == "__main__":
    main()
