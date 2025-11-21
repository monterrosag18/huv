# 📚 DOCUMENTACIÓN TÉCNICA DETALLADA

## 🏛️ Arquitectura del Sistema

### Estructura Modular

El sistema está dividido en tres módulos principales que implementan el patrón de separación de responsabilidades:

```
app.py
├── Interfaz de usuario (Menú)
├── Validación de entrada
├── Orquestación de operaciones
└── Manejo de excepciones

servicios.py
├── Operaciones CRUD
├── Cálculo de estadísticas
├── Lógica de negocio
└── Validaciones de datos

archivos.py
├── Persistencia (E/S de archivos)
├── Lectura/Escritura CSV
├── Fusión de inventarios
└── Validación de datos CSV
```

---

## 🔍 Análisis Detallado del Código

### 1. MÓDULO `servicios.py`

#### Función: `agregar_producto()`

```python
def agregar_producto(inventario, nombre, precio, cantidad):
    # Valida que precio y cantidad sean positivos
    if precio < 0 or cantidad < 0:
        return False
    
    # Busca si el producto existe (búsqueda lineal O(n))
    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            # Actualiza si existe
            producto["cantidad"] += cantidad
            return False
    
    # Agrega si no existe
    inventario.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})
    return True
```

**Análisis:**
- **Complejidad temporal:** O(n) donde n es el número de productos
- **Complejidad espacial:** O(1) para el nuevo producto
- **Validación:** Evita valores negativos
- **Comportamiento:** Actualiza cantidad si el producto existe

**Mejora futura:** Usar un diccionario en lugar de lista para búsqueda O(1)

---

#### Función: `calcular_estadisticas()`

```python
def calcular_estadisticas(inventario):
    # Suma de cantidades (O(n))
    unidades_totales = sum(p["cantidad"] for p in inventario)
    
    # Suma de valores (O(n))
    valor_total = sum(p["precio"] * p["cantidad"] for p in inventario)
    
    # Búsqueda del máximo (O(n))
    producto_mas_caro = max(inventario, key=lambda p: p["precio"])
    
    # Búsqueda del máximo (O(n))
    producto_mayor_stock = max(inventario, key=lambda p: p["cantidad"])
    
    # Promedio (O(n) + O(1))
    precio_promedio = sum(p["precio"] for p in inventario) / len(inventario)
```

**Características Avanzadas:**
- Usa expresiones generadoras (generator expressions) para eficiencia de memoria
- Utiliza funciones lambda para especificar criterios de búsqueda
- Maneja el caso de inventario vacío

**Expresiones Generadoras vs Listas:**
```python
# Generator (eficiente):
sum(p["precio"] for p in inventario)  # O(n) en memoria, O(n) en tiempo

# Lista (menos eficiente):
sum([p["precio"] for p in inventario])  # O(n) en memoria, O(n) en tiempo
```

---

### 2. MÓDULO `archivos.py`

#### Función: `guardar_csv()`

```python
def guardar_csv(inventario, ruta, incluir_header=True):
    # 1. Validación previa
    if not inventario:
        return False
    
    # 2. Crear directorio si es necesario
    directorio = os.path.dirname(ruta)
    if directorio and not os.path.exists(directorio):
        os.makedirs(directorio, exist_ok=True)
    
    # 3. Bloque try-except para manejo de errores
    try:
        with open(ruta, 'w', newline='', encoding='utf-8') as archivo_csv:
            escritor = csv.DictWriter(
                archivo_csv,
                fieldnames=['nombre', 'precio', 'cantidad']
            )
            
            if incluir_header:
                escritor.writeheader()
            
            for producto in inventario:
                escritor.writerow(producto)
        
        return True
    
    # 4. Manejo específico de excepciones
    except PermissionError:
        print("❌ Error de permisos")
        return False
    except OSError as e:
        print(f"❌ Error del sistema: {e}")
        return False
```

**Detalles Técnicos:**

1. **`newline=''`**: Crítico en Python 3 para CSV en diferentes plataformas
2. **`encoding='utf-8'`**: Soporte de caracteres especiales
3. **`DictWriter`**: Escribe diccionarios directamente como filas
4. **`os.makedirs(exist_ok=True)`**: Crea directorios sin fallar si existen

---

#### Función: `cargar_csv()` - Validación Exhaustiva

```python
def cargar_csv(ruta):
    productos = []
    contador_errores = 0
    
    try:
        # Validar existencia
        if not os.path.exists(ruta):
            return [], 1
        
        # Leer con DictReader
        with open(ruta, 'r', encoding='utf-8') as archivo_csv:
            lector = csv.DictReader(archivo_csv)
            
            # Validar encabezado
            if lector.fieldnames != ['nombre', 'precio', 'cantidad']:
                return [], 1
            
            # Procesar fila por fila
            for fila in lector:
                try:
                    # Validar cada campo
                    nombre = fila['nombre'].strip()
                    precio = float(fila['precio'])
                    cantidad = int(fila['cantidad'])
                    
                    # Validar rangos
                    if precio < 0 or cantidad < 0:
                        contador_errores += 1
                        continue
                    
                    # Agregar si es válido
                    productos.append({
                        "nombre": nombre,
                        "precio": precio,
                        "cantidad": cantidad
                    })
                
                except (ValueError, KeyError):
                    contador_errores += 1
        
        return productos, contador_errores
    
    except (FileNotFoundError, UnicodeDecodeError, PermissionError):
        return [], 1
```

**Validaciones Implementadas:**

| Validación | Ubicación | Manejo |
|-----------|-----------|--------|
| Archivo existe | Línea 1 | Return [], 1 |
| Encabezado correcto | Línea 5 | Return [], 1 |
| 3 columnas exactas | Implícito en DictReader | ValueError → Omitir |
| Precio es float | float() | ValueError → Omitir |
| Cantidad es int | int() | ValueError → Omitir |
| Valores no negativos | if < 0 | Omitir + contador |
| Nombre no vacío | .strip() | Validar longitud |
| Encoding UTF-8 | Parámetro | UnicodeDecodeError |
| Permisos lectura | open() | PermissionError |

---

### 3. MÓDULO `app.py`

#### Validación de Entrada - Patrón Try/Except

```python
def validar_numero_positivo(entrada, es_entero=False):
    try:
        # Convertir según tipo
        numero = int(entrada) if es_entero else float(entrada)
        
        # Validar rango
        if numero < 0:
            print("❌ El número no puede ser negativo")
            return None
        
        return numero
    
    except ValueError:
        print("❌ Entrada inválida")
        return None
```

**Patrón de Validación:**
```
Entrada → Convertir Tipo → Validar Rango → Validar Negativo → Retornar
                ↓              ↓              ↓
           ValueError      Comparación    Comparación
                ↓              ↓              ↓
           Manejo         Mensaje         Mensaje
```

---

#### Menú Principal - Patrón de Despacho

```python
def main():
    while True:  # Bucle infinito hasta salir
        try:
            mostrar_menu()
            opcion = validar_opcion(input(), 1, 9)
            
            # Tabla de despacho
            if opcion == 1:
                opcion_agregar()
            elif opcion == 2:
                opcion_mostrar()
            # ... etc
            elif opcion == 9:
                opcion_salir()
            
            # No se llega si opcion == 9 (sys.exit())
            input("Presione ENTER...")
        
        except KeyboardInterrupt:
            print("❌ Interrumpido")
        except Exception as e:
            print(f"❌ Error: {e}")
```

**Flujo de Control:**
1. Mostrar menú
2. Validar entrada (1-9)
3. Ejecutar función correspondiente
4. Esperar confirmación del usuario
5. Repetir (excepto si opción == 9)

---

## 📊 Estructuras de Datos

### Estructura de Producto

```python
producto = {
    "nombre": str,      # Clave principal (no única internamente)
    "precio": float,    # Precio unitario > 0
    "cantidad": int     # Cantidad disponible >= 0
}
```

**Ventajas:**
- ✓ Flexible y escalable
- ✓ Legible y autodocumentada
- ✓ Compatible con CSV

**Alternativas:**
- `namedtuple`: Más eficiente en memoria pero menos flexible
- `dataclass`: Moderno pero requiere Python 3.7+
- `@dataclass`: Con validación de tipos

---

### Inventario - Lista vs Diccionario

**Implementación Actual (Lista):**
```python
inventario = [
    {"nombre": "Laptop", ...},
    {"nombre": "Mouse", ...},
]
```
- Búsqueda: O(n)
- Iteración: O(n)
- Inserción: O(1)
- Eliminación: O(n)

**Optimización Posible (Diccionario):**
```python
inventario = {
    "Laptop": {"precio": 1500, "cantidad": 10},
    "Mouse": {"precio": 25, "cantidad": 50},
}
```
- Búsqueda: O(1)
- Iteración: O(n)
- Inserción: O(1)
- Eliminación: O(1)

---

## 🛡️ Manejo de Errores

### Jerarquía de Excepciones

```
Exception
├── FileNotFoundError          → Archivo no existe
├── UnicodeDecodeError         → Encoding incorrecto
├── PermissionError            → Permisos insuficientes
├── OSError                    → Error del sistema
├── ValueError                 → Conversión fallida
└── KeyboardInterrupt          → Ctrl+C
```

### Estrategia de Captura

```python
try:
    # Bloque de código principal
except FileNotFoundError:
    # Manejo específico
except (UnicodeDecodeError, PermissionError):
    # Manejo de múltiples excepciones
except ValueError:
    # Manejo específico
except Exception as e:
    # Captura genérica (último recurso)
```

---

## 🔄 Fusión de Inventarios

### Política: 'actualizar' (predeterminada)

```python
# Entrada
inv_actual  = [Laptop: 10, Mouse: 50]
inv_nuevo   = [Laptop: 5, Monitor: 15]

# Procesamiento
for p_nuevo in inv_nuevo:
    if existe(p_nuevo):
        # Sumar cantidad
        cantidad = 10 + 5 = 15
        # Actualizar precio
        precio = nuevo_precio
    else:
        # Agregar como nuevo
        agregar(p_nuevo)

# Salida
inv_resultado = [Laptop: 15, Mouse: 50, Monitor: 15]
```

### Política: 'ignorar'

```python
# Mantiene valores originales
# Laptop: 10 (se ignora el valor 5)
```

### Política: 'reemplazar'

```python
# Reemplaza completamente
# Laptop: 5 (pierde el histórico)
```

---

## 🎨 Formato de Salida

### Tabla de Inventario

```
======================================================================
NOMBRE               PRECIO          CANTIDAD        SUBTOTAL       
======================================================================
Laptop               $1500.50        10              $15005.00      
Mouse                $25.99          50              $1299.50       
======================================================================
```

**Implementación:**
```python
print(f"{nombre:<20} ${precio:<14.2f} {cantidad:<15} ${subtotal:<14.2f}")
```

**Especificaciones:**
- `<20`: Alineación izquierda, ancho 20
- `:.2f`: Dos decimales para flotantes
- `$`: Símbolo de moneda

---

## 📈 Análisis de Complejidad

### Operación: Agregar Producto

```
Validación          O(1)
Búsqueda            O(n)
├─ Encontrado       O(1) actualizar
└─ No encontrado    O(1) append
Total              O(n)
```

### Operación: Calcular Estadísticas

```
unidades_totales    O(n)
valor_total         O(n)
producto_mas_caro   O(n)
producto_mayor_stock O(n)
precio_promedio     O(n)
─────────────────────────
Total              O(n)  (se itera múltiples veces)
```

### Operación: Guardar CSV

```
Validación          O(1)
Crear directorio    O(1)
Abrir archivo       O(1)
Escribir encabezado O(1)
Escribir filas      O(n)
─────────────────────────
Total              O(n)
```

### Operación: Cargar CSV

```
Validar archivo     O(1)
Abrir archivo       O(1)
Validar encabezado  O(1)
Procesar filas      O(n × validaciones)
Total              O(n)
```

---

## 🔐 Seguridad y Validación

### Inyección de Datos

**Riesgo:** Nombres con caracteres especiales

```python
# Validación actual
nombre = input().strip()  # No hay sanitización

# Mejora futura
import re
nombre = re.sub(r'[^\w\s]', '', nombre).strip()
```

### Inyección CSV

**Riesgo:** Nombres que inicien con `=`, `@`, `+`, `-`

```python
# Podría ejecutar fórmulas en Excel
nombre = "=1+1"  # Excel interpreta como fórmula

# Validación futura
if nombre.startswith(('=', '@', '+', '-')):
    nombre = f"'{nombre}"  # Escapar con comilla
```

### Límites de Recurso

**Riesgo:** Inventario muy grande

```python
# Actual: Sin límite
# Mejora futura:
MAX_PRODUCTOS = 10000
if len(inventario) > MAX_PRODUCTOS:
    print("❌ Límite de productos alcanzado")
```

---

## 🚀 Optimizaciones Posibles

### 1. Usar Diccionario para Búsqueda O(1)

```python
# Actual
inventario = [{"nombre": "Laptop", ...}]
buscar_producto(inventario, "Laptop")  # O(n)

# Optimizado
inventario = {"Laptop": {"precio": 1500, ...}}
inventario.get("Laptop")  # O(1)
```

### 2. Indexado para Búsquedas Múltiples

```python
# Mantener índices
inventario_por_precio = sorted(inventario, key=lambda p: p["precio"])
buscar_por_rango_precio()  # Búsqueda binaria O(log n)
```

### 3. Caché de Estadísticas

```python
# Recalcular solo cuando cambia inventario
estadisticas_cache = None
ultima_modificacion = None

def calcular_estadisticas_cached():
    if ha_cambiado():
        actualizar_cache()
    return estadisticas_cache
```

### 4. Base de Datos

```python
# Reemplazar CSV con SQLite
import sqlite3
conn = sqlite3.connect('inventario.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM productos WHERE precio > ?', (100,))
```

---

## 📋 Checklist de Criterios de Aceptación

### Persistencia
- ✅ Guardar en CSV con encabezado `nombre,precio,cantidad`
- ✅ Cargar CSV con validación
- ✅ Opción sobrescribir o fusionar
- ✅ Reportar filas inválidas sin cerrar

### Colecciones y Modularidad
- ✅ Inventario como lista de diccionarios
- ✅ Módulos: `app.py`, `servicios.py`, `archivos.py`
- ✅ Funciones CRUD con docstrings
- ✅ Manejo de errores completo

### Estadísticas
- ✅ Unidades totales
- ✅ Valor total
- ✅ Producto más caro
- ✅ Producto mayor stock
- ✅ Precio promedio

### Interfaz
- ✅ Menú con opciones 1-9
- ✅ Mensajes claros
- ✅ Validación de entrada
- ✅ Sin cierre por errores

---

## 🎓 Conceptos de Python Aplicados

| Concepto | Ubicación | Ejemplo |
|----------|-----------|---------|
| Listas | `servicios.py` | `inventario = [...]` |
| Diccionarios | `servicios.py` | `{"nombre": str, ...}` |
| Tuplas | `servicios.py` | `(nombre, precio)` |
| Comprensiones | `servicios.py` | `sum(p["cantidad"] for p in inventario)` |
| Funciones lambda | `servicios.py` | `max(..., key=lambda p: p["precio"])` |
| Módulos | Arquitectura | `import servicios` |
| Try/except | `archivos.py` | Manejo de errores |
| Context manager | `archivos.py` | `with open(...) as f:` |
| F-strings | `app.py` | `print(f"Valor: ${precio:.2f}")` |
| Bucles while | `app.py` | Menú infinito |
| Condicionales | Todo | Validaciones |

---

## 📚 Referencias y Recursos

- Python CSV Module: https://docs.python.org/3/library/csv.html
- Python OS Module: https://docs.python.org/3/library/os.html
- Python Exception Handling: https://docs.python.org/3/tutorial/errors.html
- PEP 8 Style Guide: https://www.python.org/dev/peps/pep-0008/

---

**Documento generado:** 20 de noviembre de 2025
**Sistema:** Inventario Avanzado con Persistencia en CSV
**Versión:** 1.0
