"""
MÓDULO DE PERSISTENCIA - MANEJO DE ARCHIVOS CSV
================================================
Este módulo contiene funciones para guardar y cargar inventarios desde archivos CSV.
Incluye validaciones exhaustivas y manejo de errores para asegurar la integridad de los datos.

Formato CSV esperado:
    nombre,precio,cantidad
    Laptop,1500.50,10
    Mouse,25.99,50
"""

import os
import csv


def guardar_csv(inventario, ruta, incluir_header=True):
    """
    Guarda el inventario en un archivo CSV con formato: nombre,precio,cantidad.
    
    Parámetros:
        inventario (list): Lista de diccionarios con productos.
        ruta (str): Ruta del archivo donde se guardará el CSV.
        incluir_header (bool): Si True, incluye encabezado en el archivo (default: True).
    
    Retorna:
        bool: True si se guardó correctamente, False en caso de error.
    
    Validaciones:
        - Verifica que el inventario no esté vacío.
        - Valida permisos de escritura en la ruta.
        - Maneja excepciones de escritura y permisos.
    
    Ejemplo:
        guardar_csv(inventario, "inventario.csv")
    """
    
    # Validar que el inventario no esté vacío
    if not inventario:
        print("❌ Error: No se puede guardar un inventario vacío.")
        print("   Por favor, agregue al menos un producto.")
        return False
    
    # Bloque try-except para manejar errores de escritura
    try:
        # Crear el directorio si no existe (solo el último nivel)
        directorio = os.path.dirname(ruta)
        if directorio and not os.path.exists(directorio):
            print(f"⚠️  El directorio '{directorio}' no existe. Creando...")
            os.makedirs(directorio, exist_ok=True)
        
        # Abrir el archivo en modo escritura ('w') con codificación UTF-8
        # El parámetro 'newline=""' es importante para CSV en Windows/Linux
        with open(ruta, 'w', newline='', encoding='utf-8') as archivo_csv:
            # Crear un objeto escritor CSV
            escritor = csv.DictWriter(
                archivo_csv,
                fieldnames=['nombre', 'precio', 'cantidad']
            )
            
            # Escribir encabezado si se solicita
            if incluir_header:
                escritor.writeheader()
            
            # Escribir cada producto como una fila
            for producto in inventario:
                # Validar que el producto tenga todas las claves necesarias
                if all(key in producto for key in ['nombre', 'precio', 'cantidad']):
                    escritor.writerow(producto)
                else:
                    # Si el producto no tiene las claves, mostrar advertencia
                    print(f"⚠️  Advertencia: Producto incompleto omitido: {producto}")
        
        # Mostrar mensaje de éxito con la ruta absoluta
        ruta_absoluta = os.path.abspath(ruta)
        print(f"\n✅ Inventario guardado exitosamente en: {ruta_absoluta}")
        print(f"   ({len(inventario)} productos guardados)")
        return True
    
    # Manejar error: archivo no puede escribirse (permisos insuficientes)
    except PermissionError:
        print("❌ Error de permisos: No tiene permisos para escribir en esta ubicación.")
        print(f"   Intente guardar en una carpeta diferente o verifique los permisos.")
        return False
    
    # Manejar error: ruta inválida o directorio no existe
    except OSError as e:
        print(f"❌ Error del sistema: No se puede escribir en la ruta especificada.")
        print(f"   Detalles: {e}")
        return False
    
    # Manejar cualquier otro error inesperado
    except Exception as e:
        print(f"❌ Error inesperado al guardar el archivo: {e}")
        return False


def cargar_csv(ruta):
    """
    Carga productos desde un archivo CSV con validación exhaustiva.
    
    Parámetros:
        ruta (str): Ruta del archivo CSV a cargar.
    
    Retorna:
        tuple: (lista_productos, contador_errores) donde:
            - lista_productos: Lista de diccionarios con productos válidos
            - contador_errores: Número de filas inválidas omitidas
    
    Validaciones:
        - Verifica que el archivo exista.
        - Valida encabezado: debe ser nombre,precio,cantidad (en ese orden).
        - Cada fila debe tener exactamente 3 columnas.
        - precio se convierte a float y debe ser >= 0.
        - cantidad se convierte a int y debe ser >= 0.
        - Omite filas inválidas y acumula contador de errores.
    
    Manejo de errores:
        - FileNotFoundError: archivo no existe.
        - UnicodeDecodeError: problemas de codificación.
        - ValueError: datos inválidos en precio o cantidad.
        - Otros errores inesperados.
    
    Ejemplo:
        productos, errores = cargar_csv("inventario.csv")
        print(f"Cargados {len(productos)} productos, {errores} filas con error")
    """
    
    # Inicializar lista de productos y contador de errores
    productos_cargados = []
    contador_errores = 0
    
    # Bloque try-except para manejar excepciones
    try:
        # Validar que el archivo exista
        if not os.path.exists(ruta):
            print(f"❌ Error: El archivo '{ruta}' no existe.")
            return [], 1
        
        # Verificar que sea un archivo (no un directorio)
        if not os.path.isfile(ruta):
            print(f"❌ Error: '{ruta}' no es un archivo válido.")
            return [], 1
        
        # Abrir el archivo en modo lectura con codificación UTF-8
        with open(ruta, 'r', encoding='utf-8') as archivo_csv:
            # Crear un objeto lector CSV que devuelve diccionarios
            lector = csv.DictReader(archivo_csv)
            
            # Validar que el archivo tenga un encabezado
            if lector.fieldnames is None:
                print("❌ Error: El archivo CSV está vacío o no tiene encabezado.")
                return [], 1
            
            # Validar que el encabezado sea exactamente: nombre, precio, cantidad
            encabezado_esperado = ['nombre', 'precio', 'cantidad']
            if lector.fieldnames != encabezado_esperado:
                print(f"❌ Error: El encabezado no es válido.")
                print(f"   Esperado: {','.join(encabezado_esperado)}")
                print(f"   Encontrado: {','.join(lector.fieldnames)}")
                return [], 1
            
            # Procesar cada fila del archivo
            numero_fila = 2  # Comenzar en 2 (ya que la fila 1 es el encabezado)
            for fila in lector:
                try:
                    # Extraer los valores de la fila
                    nombre = fila.get('nombre', '').strip()
                    precio_str = fila.get('precio', '').strip()
                    cantidad_str = fila.get('cantidad', '').strip()
                    
                    # Validar que el nombre no esté vacío
                    if not nombre:
                        print(f"⚠️  Fila {numero_fila}: Nombre vacío. Omitida.")
                        contador_errores += 1
                        numero_fila += 1
                        continue
                    
                    # Validar que precio y cantidad no estén vacíos
                    if not precio_str or not cantidad_str:
                        print(f"⚠️  Fila {numero_fila}: Precio o cantidad vacíos. Omitida.")
                        contador_errores += 1
                        numero_fila += 1
                        continue
                    
                    # Convertir precio a float
                    try:
                        precio = float(precio_str)
                    except ValueError:
                        print(f"⚠️  Fila {numero_fila}: Precio '{precio_str}' no es un número. Omitida.")
                        contador_errores += 1
                        numero_fila += 1
                        continue
                    
                    # Convertir cantidad a int
                    try:
                        cantidad = int(cantidad_str)
                    except ValueError:
                        print(f"⚠️  Fila {numero_fila}: Cantidad '{cantidad_str}' no es un número entero. Omitida.")
                        contador_errores += 1
                        numero_fila += 1
                        continue
                    
                    # Validar que precio sea no negativo
                    if precio < 0:
                        print(f"⚠️  Fila {numero_fila}: Precio negativo ({precio}). Omitida.")
                        contador_errores += 1
                        numero_fila += 1
                        continue
                    
                    # Validar que cantidad sea no negativa
                    if cantidad < 0:
                        print(f"⚠️  Fila {numero_fila}: Cantidad negativa ({cantidad}). Omitida.")
                        contador_errores += 1
                        numero_fila += 1
                        continue
                    
                    # Si todas las validaciones pasaron, agregar el producto
                    producto = {
                        "nombre": nombre,
                        "precio": precio,
                        "cantidad": cantidad
                    }
                    productos_cargados.append(producto)
                    
                except Exception as e:
                    # Capturar cualquier error inesperado en esta fila
                    print(f"⚠️  Fila {numero_fila}: Error inesperado: {e}. Omitida.")
                    contador_errores += 1
                
                # Incrementar número de fila para el siguiente
                numero_fila += 1
        
        # Mostrar resumen de la carga
        print(f"\n✅ Archivo cargado: {len(productos_cargados)} productos válidos")
        if contador_errores > 0:
            print(f"⚠️  {contador_errores} fila(s) inválida(s) omitida(s)")
        
        return productos_cargados, contador_errores
    
    # Manejar error: archivo no encontrado
    except FileNotFoundError:
        print(f"❌ Error: El archivo '{ruta}' no existe o no se puede acceder.")
        return [], 1
    
    # Manejar error: problemas de codificación (archivo corrupto)
    except UnicodeDecodeError:
        print(f"❌ Error: El archivo no tiene una codificación válida (UTF-8).")
        print(f"   Intente guardar el archivo con codificación UTF-8.")
        return [], 1
    
    # Manejar error: problemas de permisos
    except PermissionError:
        print(f"❌ Error: No tiene permisos para leer el archivo '{ruta}'.")
        return [], 1
    
    # Capturar cualquier otro error inesperado
    except Exception as e:
        print(f"❌ Error inesperado al cargar el archivo: {e}")
        return [], 1


def fusionar_inventarios(inventario_actual, inventario_nuevo, politica='actualizar'):
    """
    Fusiona un inventario nuevo con el actual.
    
    Parámetros:
        inventario_actual (list): Inventario existente.
        inventario_nuevo (list): Inventario a fusionar.
        politica (str): Política de fusión para productos duplicados:
            - 'actualizar': Actualiza cantidad (suma) y precio (nuevo valor)
            - 'ignorar': Mantiene el producto actual sin cambios
            - 'reemplazar': Reemplaza completamente el producto
    
    Retorna:
        tuple: (inventario_fusionado, productos_nuevos, productos_actualizados)
            donde:
            - inventario_fusionado: Resultado de la fusión
            - productos_nuevos: Número de productos agregados
            - productos_actualizados: Número de productos modificados
    
    Ejemplo:
        inv_final, nuevos, actualizados = fusionar_inventarios(inv_actual, inv_cargado)
    """
    
    # Copiar el inventario actual para no modificar el original
    inventario_fusionado = [p.copy() for p in inventario_actual]
    
    # Contadores para reportar estadísticas
    productos_nuevos = 0
    productos_actualizados = 0
    
    # Procesar cada producto del inventario nuevo
    for producto_nuevo in inventario_nuevo:
        # Buscar si el producto ya existe en el actual
        producto_existente = None
        for producto in inventario_fusionado:
            if producto["nombre"].lower() == producto_nuevo["nombre"].lower():
                producto_existente = producto
                break
        
        # Si el producto no existe, agregarlo como nuevo
        if producto_existente is None:
            inventario_fusionado.append(producto_nuevo.copy())
            productos_nuevos += 1
        else:
            # El producto existe: aplicar política de fusión
            if politica == 'actualizar':
                # Sumar cantidad, actualizar precio al nuevo
                producto_existente["cantidad"] += producto_nuevo["cantidad"]
                producto_existente["precio"] = producto_nuevo["precio"]
                productos_actualizados += 1
            elif politica == 'reemplazar':
                # Reemplazar completamente el producto
                producto_existente["nombre"] = producto_nuevo["nombre"]
                producto_existente["precio"] = producto_nuevo["precio"]
                producto_existente["cantidad"] = producto_nuevo["cantidad"]
                productos_actualizados += 1
            # Si politica == 'ignorar', no hacer nada
    
    return inventario_fusionado, productos_nuevos, productos_actualizados
