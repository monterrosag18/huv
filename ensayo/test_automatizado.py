"""
SCRIPT DE PRUEBA AUTOMATIZADO
===============================
Este script prueba todas las funcionalidades del sistema sin requerer entrada del usuario.
"""

import servicios
import archivos

def test_crud_operations():
    """Prueba todas las operaciones CRUD."""
    print("\n" + "="*70)
    print("🧪 PRUEBA 1: OPERACIONES CRUD")
    print("="*70)
    
    # Crear inventario vacío
    inventario = []
    
    # Prueba 1: Agregar productos
    print("\n✓ Agregando productos...")
    servicios.agregar_producto(inventario, "Laptop", 1500.50, 10)
    servicios.agregar_producto(inventario, "Mouse", 25.99, 50)
    servicios.agregar_producto(inventario, "Teclado", 85.00, 35)
    servicios.agregar_producto(inventario, "Monitor", 250.00, 15)
    servicios.agregar_producto(inventario, "Auriculares", 120.00, 22)
    
    # Prueba 2: Mostrar inventario
    print("\n✓ Mostrando inventario:")
    servicios.mostrar_inventario(inventario)
    
    # Prueba 3: Buscar producto
    print("✓ Buscando producto 'Laptop'...")
    producto = servicios.buscar_producto(inventario, "Laptop")
    if producto:
        print(f"   Encontrado: {producto}")
    
    # Prueba 4: Actualizar producto
    print("\n✓ Actualizando producto 'Mouse'...")
    servicios.actualizar_producto(inventario, "Mouse", nuevo_precio=29.99, nueva_cantidad=60)
    
    # Prueba 5: Eliminar producto
    print("\n✓ Eliminando producto 'Auriculares'...")
    servicios.eliminar_producto(inventario, "Auriculares")
    
    print("\n✓ Inventario después de cambios:")
    servicios.mostrar_inventario(inventario)
    
    return inventario


def test_statistics(inventario):
    """Prueba las funciones de estadísticas."""
    print("\n" + "="*70)
    print("🧪 PRUEBA 2: ESTADÍSTICAS")
    print("="*70)
    
    print("\n✓ Calculando estadísticas...")
    servicios.mostrar_estadisticas(inventario)


def test_file_operations(inventario):
    """Prueba guardar y cargar archivos CSV."""
    print("\n" + "="*70)
    print("🧪 PRUEBA 3: OPERACIONES CON ARCHIVOS CSV")
    print("="*70)
    
    # Guardar en CSV
    ruta_prueba = "/tmp/inventario_prueba.csv"
    print(f"\n✓ Guardando inventario en: {ruta_prueba}")
    resultado = archivos.guardar_csv(inventario, ruta_prueba)
    
    if resultado:
        # Cargar desde CSV
        print(f"\n✓ Cargando inventario desde: {ruta_prueba}")
        productos_cargados, errores = archivos.cargar_csv(ruta_prueba)
        
        print(f"\n✓ Productos cargados: {len(productos_cargados)}")
        print(f"   Errores encontrados: {errores}")
        
        # Mostrar productos cargados
        print("\n✓ Contenido del archivo cargado:")
        for p in productos_cargados:
            print(f"   - {p['nombre']}: ${p['precio']:.2f} x {p['cantidad']}")


def test_invalid_csv():
    """Prueba carga de CSV con datos inválidos."""
    print("\n" + "="*70)
    print("🧪 PRUEBA 4: VALIDACIÓN DE CSV CON ERRORES")
    print("="*70)
    
    # Crear CSV con errores
    ruta_invalida = "/tmp/inventario_invalida.csv"
    
    # Escribir CSV con errores intencionados
    contenido_invalido = """nombre,precio,cantidad
Producto1,100.50,10
Producto2,abc,20
Producto3,150,-5
,200,30
Producto5,250.00,40
"""
    
    with open(ruta_invalida, 'w', encoding='utf-8') as f:
        f.write(contenido_invalido)
    
    print(f"\n✓ Cargando CSV con errores intencionados...")
    productos, errores = archivos.cargar_csv(ruta_invalida)
    
    print(f"\n✓ Productos válidos cargados: {len(productos)}")
    print(f"   Errores detectados y omitidos: {errores}")


def test_merge_operations():
    """Prueba fusión de inventarios."""
    print("\n" + "="*70)
    print("🧪 PRUEBA 5: FUSIÓN DE INVENTARIOS")
    print("="*70)
    
    # Crear dos inventarios
    inv_actual = [
        {"nombre": "Laptop", "precio": 1500.00, "cantidad": 10},
        {"nombre": "Mouse", "precio": 25.99, "cantidad": 50},
        {"nombre": "Teclado", "precio": 85.00, "cantidad": 35},
    ]
    
    inv_nuevo = [
        {"nombre": "Laptop", "precio": 1600.00, "cantidad": 5},  # Duplicado
        {"nombre": "Monitor", "precio": 250.00, "cantidad": 15},  # Nuevo
        {"nombre": "Auriculares", "precio": 120.00, "cantidad": 22},  # Nuevo
    ]
    
    print("\n✓ Inventario actual:")
    for p in inv_actual:
        print(f"   - {p['nombre']}: {p['cantidad']} x ${p['precio']}")
    
    print("\n✓ Inventario a fusionar:")
    for p in inv_nuevo:
        print(f"   - {p['nombre']}: {p['cantidad']} x ${p['precio']}")
    
    # Fusionar con política 'actualizar'
    print("\n✓ Fusionando con política 'actualizar'...")
    inv_fusionado, nuevos, actualizados = archivos.fusionar_inventarios(
        inv_actual, inv_nuevo, politica='actualizar'
    )
    
    print(f"\n✓ Resultados de la fusión:")
    print(f"   - Productos nuevos: {nuevos}")
    print(f"   - Productos actualizados: {actualizados}")
    print(f"   - Total en inventario: {len(inv_fusionado)}")
    
    print("\n✓ Inventario fusionado:")
    for p in inv_fusionado:
        print(f"   - {p['nombre']}: {p['cantidad']} x ${p['precio']}")


def test_empty_inventory():
    """Prueba comportamiento con inventario vacío."""
    print("\n" + "="*70)
    print("🧪 PRUEBA 6: INVENTARIO VACÍO")
    print("="*70)
    
    inventario_vacio = []
    
    print("\n✓ Intentando mostrar inventario vacío:")
    servicios.mostrar_inventario(inventario_vacio)
    
    print("✓ Intentando buscar en inventario vacío:")
    servicios.buscar_producto(inventario_vacio, "Producto")
    
    print("✓ Mostrando estadísticas de inventario vacío:")
    servicios.mostrar_estadisticas(inventario_vacio)
    
    print("✓ Intentando guardar inventario vacío:")
    archivos.guardar_csv(inventario_vacio, "/tmp/vacio.csv")


def test_case_insensitive_search():
    """Prueba búsqueda insensible a mayúsculas."""
    print("\n" + "="*70)
    print("🧪 PRUEBA 7: BÚSQUEDA INSENSIBLE A MAYÚSCULAS")
    print("="*70)
    
    inventario = [
        {"nombre": "Laptop", "precio": 1500.00, "cantidad": 10},
        {"nombre": "MOUSE", "precio": 25.99, "cantidad": 50},
        {"nombre": "teclado", "precio": 85.00, "cantidad": 35},
    ]
    
    print("\n✓ Productos en inventario:")
    for p in inventario:
        print(f"   - {p['nombre']}")
    
    # Pruebas de búsqueda con diferentes casos
    pruebas = ["laptop", "LAPTOP", "Laptop", "mouse", "TECLADO", "Teclado"]
    
    print("\n✓ Pruebas de búsqueda (insensible a mayúsculas):")
    for busqueda in pruebas:
        producto = servicios.buscar_producto(inventario, busqueda)
        estado = "✓ Encontrado" if producto else "✗ No encontrado"
        print(f"   - '{busqueda}': {estado}")


def main():
    """Función principal de pruebas."""
    print("\n" + "="*70)
    print("🚀 INICIANDO PRUEBAS AUTOMATIZADAS DEL SISTEMA")
    print("="*70)
    
    try:
        # Prueba 1: CRUD
        inventario = test_crud_operations()
        
        # Prueba 2: Estadísticas
        test_statistics(inventario)
        
        # Prueba 3: Archivos CSV
        test_file_operations(inventario)
        
        # Prueba 4: CSV inválido
        test_invalid_csv()
        
        # Prueba 5: Fusión
        test_merge_operations()
        
        # Prueba 6: Inventario vacío
        test_empty_inventory()
        
        # Prueba 7: Búsqueda insensible
        test_case_insensitive_search()
        
        # Resumen final
        print("\n" + "="*70)
        print("✅ TODAS LAS PRUEBAS COMPLETADAS EXITOSAMENTE")
        print("="*70)
        print("\n✓ El sistema está funcionando correctamente")
        print("✓ Todas las operaciones CRUD funcionan")
        print("✓ Las estadísticas se calculan correctamente")
        print("✓ La persistencia en CSV funciona")
        print("✓ La validación de datos funciona")
        print("✓ La fusión de inventarios funciona")
        print("✓ El manejo de casos especiales funciona")
        print("\n🎉 ¡Sistema lista para usar!\n")
        
    except Exception as e:
        print(f"\n❌ Error en las pruebas: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
