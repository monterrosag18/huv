"""
GENERADOR DE DIAGRAMA DE FLUJO ASCII
====================================
Este script genera un diagrama de flujo visual del sistema en formato ASCII.
"""

def generar_diagrama_ascii():
    """Genera un diagrama de flujo en formato ASCII."""
    
    diagrama = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                    DIAGRAMA DE FLUJO - SISTEMA DE INVENTARIO               ║
║                                                                              ║
║                              ┌──────────────┐                               ║
║                              │    INICIO    │                               ║
║                              └──────┬───────┘                               ║
║                                     │                                       ║
║                              ┌──────▼────────┐                              ║
║                              │  MENÚ PRINCIPAL                             ║
║                              │ (Opciones 1-9)                              ║
║                              └──────┬────────┘                              ║
║                                     │                                       ║
║        ┌────────────────────────────┼────────────────────────────┐          ║
║        │                            │                            │          ║
║        ▼                            ▼                            ▼          ║
║   ┌─────────┐              ┌─────────────┐               ┌──────────┐      ║
║   │1. AGREGAR                2. MOSTRAR │               │3. BUSCAR │      ║
║   │  PRODUCTO                INVENTARIO │               │ PRODUCTO │      ║
║   └────┬────┘              └──────┬─────┘               └────┬─────┘      ║
║        │                         │                           │            ║
║    ┌───▼───┐              ┌──────▼──────┐           ┌────────▼────────┐  ║
║    │Validar│              │Mostrar Tabla│           │Buscar por nombre│  ║
║    │Entrada│              │Formateada   │           │(Insensible a    │  ║
║    └───┬───┘              └──────┬──────┘           │ mayúsculas)     │  ║
║        │                         │                   └────────┬────────┘  ║
║    ┌───▼────────┐               │                           │            ║
║    │Agregar a   │               │                      ┌─────▼──────┐    ║
║    │Inventario  │               │                      │¿Encontrado?│    ║
║    └────────────┘               │                      └─┬──────┬───┘    ║
║                                 │                        │      │        ║
║                                 │                       SÍ      NO       ║
║                                 │                        │      │        ║
║                                 │                    ┌───▼──┐ ┌──▼────┐  ║
║                                 │                    │Mostrar│Mostrar │  ║
║                                 │                    │Datos  │Mensaje │  ║
║                                 │                    └───────┘└───────┘  ║
║        ┌────────────────────────┼────────────────────────────┐          ║
║        │                        │                            │          ║
║        ▼                        ▼                            ▼          ║
║   ┌──────────┐           ┌──────────┐              ┌─────────────┐     ║
║   │4.ACTUALIZ            │5.ELIMINAR               │6.ESTADÍSTICAS      ║
║   │AR PRODUCTO           │PRODUCTO │              │                    ║
║   └────┬─────┘           └──┬───┬──┘              └────────┬────────┘   ║
║        │                    │   │                         │             ║
║    ┌───▼──────────┐    ┌────▼──▼──┐              ┌────────▼────────┐   ║
║    │Buscar        │    │Confirmar  │              │Calcular:        │   ║
║    │Actualizar    │    │Eliminar?  │              │- Unidades Total │   ║
║    │Precio/Cant   │    └─┬─────┬───┘              │- Valor Total    │   ║
║    └───┬──────────┘      │     │                 │- Precio Promedio│   ║
║        │               SÍ│     │NO               │- Prod. Más Caro │   ║
║    ┌───▼──────────┐      │  ┌──▼──┐             │- Prod. May.Stock│   ║
║    │Actualizar    │  ┌───▼──▼─┐  │             └────────┬────────┘   ║
║    │Inventario    │  │Eliminar │  │                      │             ║
║    └──────────────┘  │del inv. │  │             ┌────────▼────────┐   ║
║                      └─────────┘  │             │Mostrar          │   ║
║                                   │             │Estadísticas     │   ║
║                                   │             │Formateadas      │   ║
║        ┌──────────────────────────┼─────────────┴────────┬────────┘   ║
║        │                          │                      │             ║
║        ▼                          ▼                      ▼             ║
║   ┌──────────────┐           ┌──────────────┐      ┌────────┐         ║
║   │7.GUARDAR CSV│           │8.CARGAR CSV  │      │9.SALIR │         ║
║   └────┬─────────┘           └───┬──────────┘      └───┬────┘         ║
║        │                         │                      │              ║
║    ┌───▼────────┐            ┌───▼──────┐          ┌───▼─────┐        ║
║    │Solicitar   │            │Validar   │          │¿Guardar?│        ║
║    │Ruta       │            │Encabezado│          └─┬─────┬──┘        ║
║    └───┬────────┘            └───┬──────┘           │     │           ║
║        │                         │                  SÍ    NO          ║
║    ┌───▼──────────────┐      ┌───▼──────────┐    ┌──┴─┐ ┌──┴─┐       ║
║    │Validar no vacío  │      │¿Sobrescribir │    │Save│ │Exit│       ║
║    └───┬──────────────┘      │o Fusionar?   │    └────┘ └────┘       ║
║        │                     └─┬──┬─────┬──┘                         ║
║    ┌───▼──────────────┐        │  │     │                            ║
║    │Escribir en CSV   │      SÍ │  NO │                             ║
║    └───┬──────────────┘      ┌──▼─┐ ┌──▼──┐                         ║
║        │                     │Remp│ │Fusion                         ║
║    ┌───▼──────────────┐      │lazar│ │    │                         ║
║    │Mostrar Mensaje  │      └──┬─┘ └──┬──┘                         ║
║    │"Guardado en..."  │         │      │                            ║
║    └──────────────────┘         │      │                            ║
║                            ┌────▼──────▼───┐                        ║
║                            │Actualizar     │                        ║
║                            │Inventario     │                        ║
║                            └────┬──────────┘                        ║
║        ┌───────────────────────┼───────────────────────┐            ║
║        │                       │                       │            ║
║        ▼                       ▼                       ▼            ║
║   ┌──────────────┐         ┌─────────────┐       ┌──────────┐     ║
║   │¿Opción == 9?│         │Mostrar Resumen  │       │FIN DEL  │     ║
║   └─┬──────┬────┘         └────┬────────┘       │PROGRAMA │     ║
║     │      │                   │               └─────┬────┘     ║
║     NO    SÍ                   │                     │           ║
║     │      └───────┐           │                 ┌───▼─────┐    ║
║     │              │           │                 │Mostrar  │    ║
║     │          ┌───▼───────────▼───┐             │Mensaje  │    ║
║     │          │VOLVER AL MENÚ     │             │Despedida│    ║
║     │          │(Presionar ENTER)  │             └─────────┘    ║
║     │          └───────┬───────────┘                            ║
║     │                  │                                         ║
║     └──────────────────┘                                         ║
║                                                                  ║
║                    MANEJO DE ERRORES                             ║
║                    ════════════════════                          ║
║  En CUALQUIER punto del flujo:                                   ║
║  • Entrada inválida → Mostrar Error → Reintentar                ║
║  • Archivo no encontrado → Error → Volver al Menú               ║
║  • Permisos insuficientes → Error → Volver al Menú              ║
║  • Operación cancelada → Confirmación → Volver al Menú          ║
║  • Ctrl+C → Despedida → FIN DEL PROGRAMA                        ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""
    
    return diagrama


def generar_legende():
    """Genera una leyenda del diagrama."""
    
    leyenda = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                           LEYENDA DEL DIAGRAMA                              ║
║                                                                              ║
║  SÍMBOLOS UTILIZADOS:                                                       ║
║  ┌──┐       Proceso o función a ejecutar                                    ║
║  │  │       (Rectángulo simple)                                             ║
║  └──┘                                                                       ║
║                                                                              ║
║  ◇         Decisión (Rombo)                                                 ║
║   │        Se evalúa una condición (SÍ/NO)                                 ║
║  SÍ NO                                                                       ║
║                                                                              ║
║  ──▶ ◀──   Flujo de control                                                 ║
║  │   ▲     Dirección del programa                                           ║
║  ▼   │                                                                       ║
║                                                                              ║
║  ●    Punto de decisión múltiple (5 opciones del menú)                     ║
║   ├─  Bifurcación a diferentes procesos                                    ║
║   ├─                                                                        ║
║   ├─                                                                        ║
║   └─                                                                        ║
║                                                                              ║
║  COMPONENTES PRINCIPALES:                                                   ║
║                                                                              ║
║  1. ENTRADA:                                                                ║
║     - Lectura de entrada del usuario                                        ║
║     - Validación de formato y rango                                         ║
║                                                                              ║
║  2. PROCESAMIENTO:                                                          ║
║     - Modificación del inventario en memoria                                ║
║     - Cálculo de estadísticas                                               ║
║     - Lectura/escritura de archivos                                         ║
║                                                                              ║
║  3. SALIDA:                                                                 ║
║     - Mostrar resultados formateados                                        ║
║     - Mensajes de confirmación o error                                      ║
║     - Persistencia en CSV                                                   ║
║                                                                              ║
║  4. CONTROL:                                                                ║
║     - Bucle principal while(True)                                           ║
║     - Manejo de excepciones (try/except)                                    ║
║     - Confirmaciones del usuario                                            ║
║                                                                              ║
║  FLUJO DE DATOS:                                                            ║
║                                                                              ║
║  Inventario (Variable Global):                                              ║
║  ┌─────────────────────────────────────┐                                   ║
║  │ Lista de Diccionarios               │                                   ║
║  │ [                                   │                                   ║
║  │   {"nombre": str,                   │                                   ║
║  │    "precio": float,                 │                                   ║
║  │    "cantidad": int},                │                                   ║
║  │   ...                               │                                   ║
║  │ ]                                   │                                   ║
║  └─────────────────────────────────────┘                                   ║
║           ▲                   │                                             ║
║           │                   ▼                                             ║
║      servicios.py        archivos.py                                        ║
║   (Operaciones CRUD)   (CSV read/write)                                     ║
║                                                                              ║
║  VALIDACIONES CLAVE:                                                        ║
║                                                                              ║
║  ✓ Entrada numérica: int dentro de [1-9]                                   ║
║  ✓ Precio: float >= 0                                                      ║
║  ✓ Cantidad: int >= 0                                                      ║
║  ✓ Nombre: string no vacío                                                 ║
║  ✓ Archivo CSV: encabezado válido, 3 columnas                              ║
║  ✓ Búsqueda: insensible a mayúsculas                                       ║
║                                                                              ║
║  CASOS ESPECIALES:                                                          ║
║                                                                              ║
║  • Inventario vacío: No puede guardar, muestra estadísticas vacías          ║
║  • Producto duplicado: Actualiza cantidad y precio                         ║
║  • CSV con errores: Omite filas inválidas, reporta contador de errores     ║
║  • Fusión: Permite fusionar o sobrescribir, con política configurable     ║
║  • Ctrl+C: Captura y pregunta si guardar antes de salir                   ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""
    
    return leyenda


def main():
    """Genera y muestra el diagrama."""
    diagrama = generar_diagrama_ascii()
    leyenda = generar_legende()
    
    # Guardar diagrama en archivo de texto
    with open('/home/coders/Escritorio/ensayo/DIAGRAMA_FLUJO.txt', 'w', encoding='utf-8') as f:
        f.write(diagrama)
        f.write("\n\n")
        f.write(leyenda)
    
    # Mostrar en consola
    print(diagrama)
    print(leyenda)
    
    print("\n✅ Diagrama de flujo guardado en: DIAGRAMA_FLUJO.txt")


if __name__ == "__main__":
    main()
