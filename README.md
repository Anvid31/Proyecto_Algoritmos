# Sistema de Gestión de Datos con Algoritmos Optimizados

## Descripción del Proyecto

Este proyecto implementa un sistema completo de análisis de algoritmos de ordenamiento y búsqueda, incluyendo generación de datos, análisis de rendimiento, visualización de resultados y una aplicación real de gestión de inventario.

## Características Técnicas

### Algoritmos Implementados

1. **Algoritmos de Ordenamiento:**
   - Bubble Sort (Burbuja) - O(n²)
   - Insertion Sort (Inserción) - O(n²)
   - Selection Sort (Selección) - O(n²)
   - Merge Sort (Fusión) - O(n log n)
   - Quick Sort (Rápido) - O(n log n) promedio

2. **Algoritmos de Búsqueda:**
   - Búsqueda Lineal - O(n)
   - Búsqueda Binaria - O(log n)

### Tipos de Datos Generados

- **Distribución Uniforme:** Números aleatorios uniformemente distribuidos
- **Distribución Gaussiana:** Números con distribución normal
- **Distribución Sesgada:** Números con distribución exponencial

### Tamaños de Dataset

- 100 elementos
- 1,000 elementos
- 10,000 elementos

### Dependencias

```bash
matplotlib>=3.4
numpy>=1.20
pandas>=1.2
seaborn>=0.11
```

Ejecutar todos los módulos en secuencia:

```bash
cd src
python generador_datos.py    # Genera los datasets
python analisis.py           # Análisis de rendimiento
python visualizacion.py      # Genera gráficas
python aplicacion_inventario.py  # Aplicación real
```

### Opción 2: Ejecución Individual por Módulos

#### Módulo 1 - Generación de Datos
```bash
cd src
python generador_datos.py
```
**Salida:** 9 archivos CSV en `data/datasets/`

#### Módulo 2 - Prueba de Algoritmos
```bash
cd src
python algoritmos.py
```
**Salida:** Demostración de funcionamiento de algoritmos

#### Módulo 3 - Análisis de Rendimiento
```bash
cd src
python analisis.py
```
**Salida:** 3 archivos CSV en `resultados/`
- `analisis_rendimiento_completo.csv`
- `matriz_tiempos.csv`
- `matriz_comparaciones.csv`

**⚠️ Nota:** Este proceso toma 10-15 minutos (450 experimentos totales)

#### Módulo 4 - Visualización
```bash
cd src
python visualizacion.py
```
**Salida:** 6 gráficas PNG en `graficas/`
- `tiempo_vs_tamaño.png`
- `comparaciones_vs_tamaño.png`
- `heatmap_rendimiento.png`
- `distribuciones_datos.png`
- `ranking_rendimiento.png`
- `dashboard_completo.png`

#### Módulo 5 - Aplicación Real
```bash
cd src
python aplicacion_inventario.py
```
**Salida:** Demostración del sistema de inventario


## Funcionalidades de la Aplicación Real

La aplicación de inventario (`aplicacion_inventario.py`) implementa:

1. **Clase Producto** con 5 atributos:
   - ID del producto
   - Nombre
   - Precio
   - Categoría
   - Ventas mensuales

2. **Funcionalidades principales:**
   - Generación de 1000 productos aleatorios
   - Ordenamiento por precio (Quick Sort)
   - Ordenamiento por nombre (Merge Sort)
   - Búsqueda por rango de precios
   - Top 10 productos más vendidos

## Resultados Esperados

### Análisis de Rendimiento

El sistema ejecuta cada algoritmo 10 veces por dataset y calcula:
- Tiempo promedio de ejecución
- Número de comparaciones
- Desviación estándar
- Identificación del mejor algoritmo por escenario

### Visualizaciones Generadas

1. **Gráficas de líneas:** Tiempo y comparaciones vs tamaño de datos
2. **Heatmap:** Rendimiento por algoritmo y tipo de datos
3. **Histogramas:** Distribución de los datasets
4. **Rankings:** Mejores algoritmos por criterio
5. **Dashboard:** Vista completa del análisis
