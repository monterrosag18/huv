# 🏪 SISTEMA DE GESTIÓN DE INVENTARIO AVANZADO

## 📋 Descripción General

Sistema completo de gestión de inventario en Python con funcionalidades CRUD avanzadas, persistencia en archivos CSV, estadísticas del negocio y manejo robusto de errores.

---

## 🎯 Características Principales

### 1. **Operaciones CRUD Completas**
   - ✅ **Agregar** productos al inventario
   - ✅ **Mostrar** todos los productos en formato tabla
   - ✅ **Buscar** productos por nombre
   - ✅ **Actualizar** precio y/o cantidad
   - ✅ **Eliminar** productos del inventario

### 2. **Estadísticas del Negocio**
   - 📊 Cantidad total de productos diferentes
   - 📦 Unidades totales en stock
   - 💰 Valor total del inventario
   - 📈 Precio promedio
   - 💎 Producto más caro
   - 📈 Producto con mayor stock

### 3. **Persistencia en CSV**
   - 💾 **Guardar** inventario en archivos CSV
   - 📂 **Cargar** inventario desde archivos CSV
   - 🔀 **Fusionar** o **sobrescribir** inventarios
   - ✔️ Validaciones exhaustivas de datos
   - ⚠️ Manejo de errores y archivos corruptos

### 4. **Interfaz Intuitiva**
   - 🎨 Menú principal con 9 opciones
   - 📝 Validación de entrada del usuario
   - 💬 Mensajes claros y descriptivos
   - 🛡️ Manejo de excepciones en tiempo real

---

## 📁 Estructura del Proyecto

```
ensayo/
├── app.py                      # Archivo principal con menú interactivo
├── servicios.py                # Módulo de funciones CRUD y estadísticas
├── archivos.py                 # Módulo de persistencia CSV
├── inventario_ejemplo.csv      # CSV de ejemplo con 10 productos
├── inventario_adicional.csv    # CSV de ejemplo para fusiones
├── README.md                   # Este archivo
└── DIAGRAMA_FLUJO.png          # Diagrama de flujo del sistema
```

---

## 🚀 Cómo Usar

### Requisitos
- Python 3.7 o superior
- No requiere dependencias externas

### Instalación y Ejecución

```bash
# Navegar a la carpeta del proyecto
cd /home/coders/Escritorio/ensayo

# Ejecutar la aplicación
python app.py
```

### Menú Principal

```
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
```

---

## 📚 Documentación de Módulos

### `app.py` - Aplicación Principal

**Funciones principales:**

- `main()`: Bucle principal del menú
- `opcion_agregar()`: Interfaz para agregar productos
- `opcion_mostrar()`: Mostrar inventario completo
- `opcion_buscar()`: Buscar un producto
- `opcion_actualizar()`: Actualizar producto
- `opcion_eliminar()`: Eliminar producto
- `opcion_estadisticas()`: Ver estadísticas
- `opcion_guardar_csv()`: Guardar en CSV
- `opcion_cargar_csv()`: Cargar desde CSV
- `opcion_salir()`: Salir con opción de guardar

**Validaciones:**
- ✅ Opción numérica válida (1-9)
- ✅ Precio y cantidad no negativos
- ✅ Nombres de productos no vacíos
- ✅ Manejo de Ctrl+C

---

### `servicios.py` - Funciones de Negocio

**Funciones CRUD:**

```python
agregar_producto(inventario, nombre, precio, cantidad)
# Agrega o actualiza un producto
```

```python
mostrar_inventario(inventario)
# Muestra tabla formateada
```

```python
buscar_producto(inventario, nombre)
# Retorna diccionario del producto o None
```

```python
actualizar_producto(inventario, nombre, nuevo_precio=None, nueva_cantidad=None)
# Actualiza precio/cantidad
```

```python
eliminar_producto(inventario, nombre)
# Elimina producto del inventario
```

**Funciones de Estadísticas:**

```python
calcular_estadisticas(inventario)
# Retorna diccionario con:
# - unidades_totales
# - valor_total
# - producto_mas_caro (tupla)
# - producto_mayor_stock (tupla)
# - cantidad_productos
# - precio_promedio
```

```python
mostrar_estadisticas(inventario)
# Muestra estadísticas formateadas
```

---

### `archivos.py` - Persistencia CSV

**Funciones de E/S:**

```python
guardar_csv(inventario, ruta, incluir_header=True)
# Guarda inventario en CSV
# Validaciones:
#   - Inventario no vacío
#   - Permisos de escritura
#   - Formato correcto
```

```python
cargar_csv(ruta)
# Carga y valida CSV
# Retorna: (productos_validos, contador_errores)
# Validaciones:
#   - Encabezado correcto
#   - 3 columnas por fila
#   - Precio y cantidad válidos (no negativos)
#   - Conversión de tipos correcta
```

```python
fusionar_inventarios(inventario_actual, inventario_nuevo, politica='actualizar')
# Fusiona dos inventarios
# Políticas: 'actualizar', 'ignorar', 'reemplazar'
```

---

## 📊 Estructura de Datos

### Formato de Producto

```python
producto = {
    "nombre": str,      # Nombre único del producto
    "precio": float,    # Precio unitario en dólares
    "cantidad": int     # Cantidad disponible
}
```

### Inventario

```python
inventario = [
    {"nombre": "Laptop", "precio": 1500.50, "cantidad": 10},
    {"nombre": "Mouse", "precio": 25.99, "cantidad": 50},
    ...
]
```

---

## 📄 Formato CSV

### Estructura Esperada

```
nombre,precio,cantidad
Laptop,1500.50,10
Mouse,25.99,50
Teclado,85.00,35
```

**Requisitos:**
- Encabezado: `nombre,precio,cantidad`
- Separador: coma (,)
- Codificación: UTF-8
- Cada fila: exactamente 3 columnas
- Precio: número decimal (positivo)
- Cantidad: número entero (positivo)

---

## ✨ Características Avanzadas

### 1. **Validación de Datos**

**En Carga de CSV:**
- ✅ Validación de encabezado
- ✅ Conversión de tipos segura
- ✅ Detección de valores negativos
- ✅ Manejo de filas incompletas
- ✅ Reporte de errores detallado

**En Entrada de Usuario:**
- ✅ Validación de números positivos
- ✅ Validación de opciones de menú
- ✅ Detección de nombres vacíos

### 2. **Manejo de Errores**

**Errores manejados:**
- `FileNotFoundError`: Archivo no existe
- `UnicodeDecodeError`: Archivo con encoding incorrecto
- `PermissionError`: Permisos insuficientes
- `ValueError`: Datos inválidos
- `KeyboardInterrupt`: Ctrl+C
- Excepciones genéricas

### 3. **Operaciones de Fusión**

**Políticas de Fusión:**

```
Política 'actualizar' (predeterminada):
- Suma cantidad de duplicados
- Actualiza precio al nuevo valor

Política 'ignorar':
- Mantiene el producto actual sin cambios

Política 'reemplazar':
- Reemplaza completamente el producto
```

### 4. **Lambdas y Expresiones Generadoras**

**Ejemplos en el código:**
```python
# Buscar máximo por criterio
max(inventario, key=lambda p: p["precio"])

# Calcular suma
sum(producto["cantidad"] for producto in inventario)

# Precio promedio
sum(p["precio"] for p in inventario) / len(inventario)
```

---

## 🔍 Ejemplos de Uso

### Ejemplo 1: Agregar Producto

```
Opción seleccionada: 1 - Agregar producto
Ingrese el nombre del producto: Laptop
Ingrese el precio unitario ($): 1500.50
Ingrese la cantidad disponible: 10
✅ Producto 'Laptop' agregado al inventario.
```

### Ejemplo 2: Buscar Producto

```
Opción seleccionada: 3 - Buscar producto
Ingrese el nombre del producto a buscar: Laptop
✅ Producto encontrado:
   Nombre: Laptop
   Precio: $1500.50
   Cantidad: 10 unidades
   Subtotal: $15005.00
```

### Ejemplo 3: Guardar en CSV

```
Opción seleccionada: 7 - Guardar inventario en CSV
Ingrese la ruta del archivo CSV (ej: inventario.csv): mi_inventario.csv
✅ Inventario guardado exitosamente en: /home/coders/Escritorio/ensayo/mi_inventario.csv
   (10 productos guardados)
```

### Ejemplo 4: Cargar desde CSV

```
Opción seleccionada: 8 - Cargar inventario desde CSV
Ingrese la ruta del archivo CSV: inventario_ejemplo.csv
✅ Archivo cargado: 10 productos válidos

¿Qué desea hacer?
  S - Sobrescribir el inventario actual
  N - Fusionar con el inventario actual
Seleccione opción (S/N): N

✅ Fusión completada:
   - 6 producto(s) nuevo(s) agregado(s)
   - 4 producto(s) actualizado(s)
   - Total en inventario: 14 productos
```

### Ejemplo 5: Ver Estadísticas

```
Opción seleccionada: 6 - Ver estadísticas

📊 ESTADÍSTICAS DEL INVENTARIO
======================================================================

📦 Cantidad de productos diferentes: 10
📊 Unidades totales en stock: 394 unidades
💰 Valor total del inventario: $4138.99
📈 Precio promedio por producto: $285.40
💎 Producto más caro: Laptop ($1500.50)
📈 Producto con mayor stock: Cable USB (100 unidades)
```

---

## 🛡️ Manejo de Excepciones

### Errores de Archivo

```
❌ Error: El archivo 'ruta.csv' no existe.
❌ Error: No tiene permisos para leer el archivo 'ruta.csv'.
❌ Error: El archivo no tiene una codificación válida (UTF-8).
❌ Error: No se puede guardar un inventario vacío.
```

### Errores de Validación

```
❌ Error: El precio y la cantidad no pueden ser negativos.
⚠️  Fila 5: Precio '1500abc' no es un número. Omitida.
⚠️  Fila 8: Cantidad negativa (-10). Omitida.
❌ Error: El encabezado no es válido.
```

### Errores de Entrada

```
❌ Por favor, ingrese un número entre 1 y 9.
❌ Entrada inválida. Por favor, ingrese un número válido.
❌ El nombre del producto no puede estar vacío.
```

---

## 📝 Notas de Implementación

### Búsqueda Insensible a Mayúsculas

Todos los productos se buscan comparando nombres en minúsculas:
```python
if producto["nombre"].lower() == nombre.lower():
```

### Formato de Salida

- **Precios**: `${valor:.2f}` (2 decimales)
- **Cantidades**: Números enteros
- **Tablas**: Alineadas con bordes ASCII
- **Emojis**: Para mejor UX (✅, ❌, ⚠️, 💾, etc.)

### Validación de Datos en CSV

- Encabezado exacto: `nombre,precio,cantidad`
- Conversiones seguras con try/except
- Reporte fila por fila de errores
- Omisión de filas inválidas (sin cerrar programa)

---

## 🚦 Flujo del Programa

```
INICIO
  ↓
Mostrar Menú Principal
  ↓
¿Opción válida?
  NO → Mostrar Error → Volver a Menú
  SÍ ↓
Ejecutar Opción
  ├─ Agregar → Validar → Agregar → Mensaje
  ├─ Mostrar → Mostrar Tabla
  ├─ Buscar → Buscar → Mostrar Resultado
  ├─ Actualizar → Buscar → Validar → Actualizar → Mensaje
  ├─ Eliminar → Buscar → Confirmar → Eliminar → Mensaje
  ├─ Estadísticas → Calcular → Mostrar
  ├─ Guardar CSV → Validar → Escribir → Mensaje
  ├─ Cargar CSV → Leer → Validar → Sobrescribir/Fusionar → Mensaje
  └─ Salir → ¿Guardar? → Salir
  ↓
¿Opción == Salir?
  NO → Volver a Menú
  SÍ ↓
FINAL
```

---

## 🔧 Personalización

### Cambiar Separador CSV

En `archivos.py`, línea de `DictWriter`:
```python
escritor = csv.DictWriter(archivo_csv, fieldnames=['nombre', 'precio', 'cantidad'], delimiter=';')
```

### Cambiar Política de Fusión Predeterminada

En `app.py`, función `opcion_cargar_csv()`:
```python
inv_fusionado, nuevos, actualizados = archivos.fusionar_inventarios(
    inventario, productos_cargados, politica='ignorar'  # Cambiar aquí
)
```

### Agregar Campos Adicionales

Modificar estructura en `servicios.py`:
```python
producto = {
    "nombre": nombre,
    "precio": precio,
    "cantidad": cantidad,
    "categoria": "Electrónica",  # Nuevo campo
    "proveedor": "TechSupply"     # Nuevo campo
}
```

---

## 📞 Solución de Problemas

### Problema: "UnicodeDecodeError" al cargar CSV

**Causa:** El archivo tiene encoding incorrecto
**Solución:** 
1. Abra el archivo con un editor de texto
2. Guarde como UTF-8 (Codificación → UTF-8)
3. Intente cargar de nuevo

### Problema: Permisos insuficientes al guardar

**Causa:** La carpeta no tiene permisos de escritura
**Solución:** 
1. Guarde en la carpeta home del usuario
2. Verifique permisos: `chmod u+w nombre_carpeta`

### Problema: El CSV no se reconoce

**Causa:** Encabezado incorrecto
**Solución:** Asegúrese de que la primera línea sea exactamente:
```
nombre,precio,cantidad
```

---

## 📈 Mejoras Futuras

- [ ] Base de datos en lugar de CSV
- [ ] Interfaz gráfica con tkinter
- [ ] Exportación a PDF/Excel
- [ ] Categorías de productos
- [ ] Historial de transacciones
- [ ] Búsqueda avanzada por rango de precios
- [ ] Alertas de bajo stock
- [ ] Reportes automáticos por email

---

## 👨‍💼 Detalles Técnicos

### Módulos Utilizados

- `os`: Navegación de directorios y limpiar pantalla
- `csv`: Lectura/escritura de archivos CSV
- `sys`: Control de salida del programa

### Compatibilidad

- ✅ Python 3.7+
- ✅ Windows, macOS, Linux
- ✅ Terminal/Consola estándar

### Calidad del Código

- ✅ 100+ líneas de comentarios detallados
- ✅ Docstrings en todas las funciones
- ✅ Nombres descriptivos de variables
- ✅ Manejo completo de excepciones
- ✅ Validación exhaustiva de datos

---

## 📜 Licencia

Este proyecto es educativo y de código abierto.
Úselo libremente para aprendizaje y desarrollo personal.

---

## 🎓 Conceptos de Python Aplicados

- ✅ Listas y diccionarios
- ✅ Tuplas
- ✅ Comprensiones y expresiones generadoras
- ✅ Funciones y modularización
- ✅ Manejo de excepciones (try/except/finally)
- ✅ Lectura/escritura de archivos
- ✅ Métodos de string (lower(), strip())
- ✅ Funciones lambda
- ✅ max(), sum(), len()
- ✅ Bucles while/for
- ✅ Condicionales if/elif/else

---

**¡Gracias por usar el Sistema de Gestión de Inventario! 🏪**
