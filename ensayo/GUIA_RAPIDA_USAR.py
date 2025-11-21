"""
GUÍA RÁPIDA DE USO - SISTEMA DE INVENTARIO
==========================================
Instrucciones paso a paso para usar el sistema.
"""

GUIA = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                        GUÍA RÁPIDA DE USO                                   ║
║             SISTEMA DE GESTIÓN DE INVENTARIO AVANZADO                       ║
╚══════════════════════════════════════════════════════════════════════════════╝

📌 INSTALACIÓN Y EJECUCIÓN
═════════════════════════════════════════════════════════════════════════════

1. REQUISITOS:
   ✓ Python 3.7 o superior
   ✓ Sistema operativo: Windows, macOS o Linux
   ✓ Acceso a terminal/consola

2. VERIFICAR PYTHON:
   $ python3 --version
   Python 3.x.x

3. NAVEGAR A LA CARPETA:
   $ cd /home/coders/Escritorio/ensayo

4. EJECUTAR EL PROGRAMA:
   $ python3 app.py

5. VERÁ EL MENÚ PRINCIPAL


📋 MENÚ PRINCIPAL - 9 OPCIONES
═════════════════════════════════════════════════════════════════════════════

🏪 SISTEMA DE GESTIÓN DE INVENTARIO AVANZADO

1️⃣  - Agregar producto
2️⃣  - Mostrar inventario
3️⃣  - Buscar producto
4️⃣  - Actualizar producto
5️⃣  - Eliminar producto
6️⃣  - Ver estadísticas
7️⃣  - Guardar inventario en CSV
8️⃣  - Cargar inventario desde CSV
9️⃣  - Salir


🛠️ USO DE CADA OPCIÓN
═════════════════════════════════════════════════════════════════════════════

OPCIÓN 1: AGREGAR PRODUCTO
──────────────────────────
Pasos:
  1. Seleccione opción: 1
  2. Ingrese nombre: Laptop
  3. Ingrese precio: 1500.50
  4. Ingrese cantidad: 10
  5. Verá mensaje de confirmación

✅ Resultado:
  ✅ Producto 'Laptop' agregado al inventario.

⚠️  Casos especiales:
  • Si el producto existe, se actualiza cantidad y precio
  • No permite precios ni cantidades negativas
  • El nombre no puede estar vacío


OPCIÓN 2: MOSTRAR INVENTARIO
────────────────────────────
Pasos:
  1. Seleccione opción: 2
  2. Verá tabla completa formateada

✅ Resultado:
  ======================================================================
  NOMBRE               PRECIO          CANTIDAD        SUBTOTAL       
  ======================================================================
  Laptop               $1500.50        10              $15005.00      
  Mouse                $25.99          50              $1299.50       
  ======================================================================

⚠️  Casos especiales:
  • Si está vacío, muestra: "📭 El inventario está vacío."


OPCIÓN 3: BUSCAR PRODUCTO
─────────────────────────
Pasos:
  1. Seleccione opción: 3
  2. Ingrese nombre (ej: Laptop)
  3. Verá detalles del producto

✅ Resultado:
  ✅ Producto encontrado:
     Nombre: Laptop
     Precio: $1500.50
     Cantidad: 10 unidades
     Subtotal: $15005.00

⚠️  Nota: La búsqueda NO diferencia mayúsculas
  • "laptop" = "LAPTOP" = "Laptop" ✓


OPCIÓN 4: ACTUALIZAR PRODUCTO
──────────────────────────────
Pasos:
  1. Seleccione opción: 4
  2. Ingrese nombre del producto
  3. Seleccione qué actualizar:
     1 - Actualizar solo precio
     2 - Actualizar solo cantidad
     3 - Actualizar ambos
  4. Ingrese nuevos valores
  5. Verá confirmación

✅ Resultado:
  ✏️  Precio actualizado a $1600.00
  ✏️  Cantidad actualizada a 15
  ✅ Producto 'Laptop' actualizado correctamente.


OPCIÓN 5: ELIMINAR PRODUCTO
───────────────────────────
Pasos:
  1. Seleccione opción: 5
  2. Ingrese nombre del producto
  3. Confirme: ¿Está seguro que desea eliminar 'Laptop'? (S/N)
  4. Ingrese S para confirmar

✅ Resultado:
  ✅ Producto 'Laptop' eliminado del inventario.

⚠️  Protección: Pide confirmación antes de eliminar


OPCIÓN 6: VER ESTADÍSTICAS
──────────────────────────
Pasos:
  1. Seleccione opción: 6
  2. Se calcula automáticamente

✅ Resultado:
  📊 ESTADÍSTICAS DEL INVENTARIO
  ======================================================================
  
  📦 Cantidad de productos diferentes: 5
  📊 Unidades totales en stock: 180 unidades
  💰 Valor total del inventario: $23529.40
  📈 Precio promedio por producto: $466.37
  💎 Producto más caro: Laptop ($1500.50)
  📈 Producto con mayor stock: Mouse (100 unidades)


OPCIÓN 7: GUARDAR EN CSV
───────────────────────
Pasos:
  1. Seleccione opción: 7
  2. Ingrese ruta del archivo: inventario.csv
  3. Se crea automáticamente en esa ubicación

✅ Resultado:
  ✅ Inventario guardado exitosamente en: /home/user/inventario.csv
     (5 productos guardados)

📄 Formato del archivo CSV:
  nombre,precio,cantidad
  Laptop,1500.50,10
  Mouse,25.99,50
  Teclado,85.00,35

⚠️  Comportamiento:
  • No permite guardar inventario vacío
  • Crea directorios si no existen
  • Sobrescribe archivo existente
  • Usa codificación UTF-8


OPCIÓN 8: CARGAR DESDE CSV
──────────────────────────
Pasos:
  1. Seleccione opción: 8
  2. Ingrese ruta del archivo: inventario_ejemplo.csv
  3. Se validan todos los datos
  4. Se pregunta: ¿Sobrescribir o Fusionar?
     S - Sobrescribir el inventario actual
     N - Fusionar con el inventario actual

✅ Resultado (Sobrescribir):
  ✅ Inventario sobrescrito con 10 productos.

✅ Resultado (Fusionar):
  ✅ Fusión completada:
     - 6 producto(s) nuevo(s) agregado(s)
     - 4 producto(s) actualizado(s)
     - Total en inventario: 14 productos

⚠️  Validaciones:
  • Verifica encabezado: nombre,precio,cantidad
  • Valida 3 columnas por fila
  • Convierte tipos: precio (float), cantidad (int)
  • Detecta valores negativos
  • Omite filas inválidas (no cierra el programa)
  • Reporta número de filas con error

📋 Política de Fusión (predeterminada):
  • Productos nuevos: se agregan
  • Productos existentes: suma cantidad + actualiza precio


OPCIÓN 9: SALIR
──────────────
Pasos:
  1. Seleccione opción: 9
  2. Si hay productos, pregunta: ¿Desea guardar antes de salir? (S/N)
     S - Ingrese ruta y guarde
     N - Salir sin guardar
  3. Muestra mensaje de despedida

✅ Resultado:
  ✅ ¡Gracias por usar el Sistema de Gestión de Inventario!
     ¡Hasta luego! 👋


📁 ARCHIVOS DE EJEMPLO
═════════════════════════════════════════════════════════════════════════════

El proyecto incluye dos archivos CSV de ejemplo:

1. inventario_ejemplo.csv
   • 10 productos listos para cargar
   • Incluye: Laptop, Mouse, Teclado, Monitor, etc.
   • Perfecto para pruebas iniciales

2. inventario_adicional.csv
   • 6 productos con algunos duplicados (Laptop)
   • Ideal para probar fusiones
   • Demuestra cómo se actualizan valores

Cómo usar:
  1. Opción 8 (Cargar)
  2. Ingrese: inventario_ejemplo.csv
  3. Seleccione: N (Fusionar)


⚡ EJEMPLOS PRÁCTICOS
═════════════════════════════════════════════════════════════════════════════

EJEMPLO 1: CREAR INVENTARIO DESDE CERO
─────────────────────────────────────
1. Ejecutar: python3 app.py
2. Opción 1 (Agregar):
   - Laptop, 1500, 5
   - Mouse, 30, 20
   - Teclado, 80, 15
3. Opción 2 (Mostrar) para verificar
4. Opción 6 (Estadísticas) para ver resumen
5. Opción 7 (Guardar) como: mi_tienda.csv


EJEMPLO 2: CARGAR Y FUSIONAR
─────────────────────────
1. Opción 2 (Mostrar) - inventario actual
2. Opción 8 (Cargar) - inventario_ejemplo.csv
3. Seleccione: N (Fusionar)
4. Opción 2 (Mostrar) - nuevo inventario
5. Opción 6 (Estadísticas) - vea los cambios


EJEMPLO 3: ACTUALIZAR PRECIOS
────────────────────────────
1. Opción 4 (Actualizar)
2. Nombre: Laptop
3. Opción: 1 (solo precio)
4. Nuevo precio: 1600.00
5. Opción 2 (Mostrar) - vea el cambio


🔧 SOLUCIÓN DE PROBLEMAS
═════════════════════════════════════════════════════════════════════════════

PROBLEMA: "python3: command not found"
SOLUCIÓN: 
  • Linux/Mac: Use "python3" en lugar de "python"
  • Windows: Use "python" o instale Python
  • Verifique: python3 --version


PROBLEMA: "ModuleNotFoundError: No module named 'csv'"
SOLUCIÓN:
  • El módulo 'csv' viene incluido en Python
  • Verifique que Python esté correctamente instalado


PROBLEMA: "FileNotFoundError: [Errno 2] No such file or directory"
SOLUCIÓN:
  • Asegúrese de estar en el directorio correcto
  • Use rutas absolutas: /home/user/inventario.csv
  • Verifique que el archivo exista


PROBLEMA: "PermissionError: [Errno 13] Permission denied"
SOLUCIÓN:
  • Use un directorio con permisos de escritura
  • Guarde en: /tmp/ o su carpeta home
  • Verifique permisos: chmod u+w carpeta


PROBLEMA: CSV tiene "??" en caracteres especiales
SOLUCIÓN:
  • Abra el CSV con editor de texto
  • Guarde como UTF-8 (Encoding → UTF-8)
  • Vuelva a cargar en la aplicación


PROBLEMA: Algunas filas se omiten al cargar
SOLUCIÓN:
  • Verifique el formato del CSV
  • Encabezado debe ser: nombre,precio,cantidad
  • Cada fila: exactamente 3 columnas
  • No deje columnas vacías


💡 CONSEJOS Y TRUCOS
═════════════════════════════════════════════════════════════════════════════

✓ BÚSQUEDA INSENSIBLE A MAYÚSCULAS:
  • Puede buscar "laptop", "LAPTOP" o "Laptop"
  • Todas encuentran el mismo producto

✓ MANTENER CONSISTENCIA:
  • Use nombres consistentes (ej: "Laptop" siempre)
  • Evite variaciones: "laptop" vs "LAPTOP"

✓ GUARDAR REGULARMENTE:
  • Guarde después de cambios importantes
  • Use nombres descriptivos: inventario_2025-11-20.csv

✓ RESPALDAR DATOS:
  • Haga copias de sus CSV importantes
  • Manténga versiones anteriores con fecha

✓ VALIDAR ANTES DE CARGAR:
  • Verifique el archivo CSV antes de fusionar
  • Use "Sobrescribir" con cuidado

✓ USAR EJEMPLOS:
  • Cargue inventario_ejemplo.csv para practicar
  • No afecta su inventario actual si elige "Sobrescribir"

✓ EXPLORAR OPCIONES:
  • Pruebe todas las opciones del menú
  • Experimente con fusiones para entender el flujo


📊 FLUJO DE TRABAJO TÍPICO
═════════════════════════════════════════════════════════════════════════════

DÍA 1 - CREAR INVENTARIO INICIAL:
  1. Abrir programa
  2. Opción 1 × N: Agregar todos los productos
  3. Opción 2: Verificar que sea correcto
  4. Opción 6: Ver estadísticas iniciales
  5. Opción 7: Guardar como "inventario_inicial.csv"

DÍA 2 - ACTUALIZAR STOCK:
  1. Abrir programa
  2. Opción 2: Ver inventario actual
  3. Opción 4 × N: Actualizar cantidades vendidas
  4. Opción 6: Ver nuevas estadísticas
  5. Opción 7: Guardar cambios

DÍA 3 - RECIBIR NUEVO STOCK:
  1. Crear archivo CSV con nuevos productos
  2. Abrir programa
  3. Opción 8: Cargar nuevo_stock.csv
  4. Seleccionar: N (Fusionar)
  5. Opción 2: Verificar todo
  6. Opción 7: Guardar con cambios


📞 CONTACTO Y AYUDA
═════════════════════════════════════════════════════════════════════════════

Para más información, consulte:
  • README.md - Documentación general
  • DOCUMENTACION_TECNICA.md - Análisis técnico
  • DIAGRAMA_FLUJO.txt - Diagrama visual del sistema


🎉 ¡LISTO PARA USAR!
═════════════════════════════════════════════════════════════════════════════

El sistema está completamente funcional y listo para:
  ✓ Gestionar inventarios de pequeños a medianos
  ✓ Calcular estadísticas y métricas del negocio
  ✓ Guardar y compartir datos vía CSV
  ✓ Fusionar múltiples inventarios
  ✓ Manejar errores sin perder datos

¡Comience ahora!

$ cd /home/coders/Escritorio/ensayo
$ python3 app.py

════════════════════════════════════════════════════════════════════════════════
Versión 1.0 - Fecha: 20 de noviembre de 2025
Sistema de Gestión de Inventario Avanzado
════════════════════════════════════════════════════════════════════════════════
"""

# Guardar la guía en archivo
with open('/home/coders/Escritorio/ensayo/GUIA_RAPIDA.txt', 'w', encoding='utf-8') as f:
    f.write(GUIA)

print(GUIA)
print("\n✅ Guía rápida guardada en: GUIA_RAPIDA.txt")
