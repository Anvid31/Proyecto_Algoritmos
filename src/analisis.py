"""
MÓDULO 3 - ANÁLISIS DE RENDIMIENTO
Sistema de análisis completo para algoritmos de ordenamiento

Requisitos del taller:
- Ejecutar cada algoritmo 10 veces por dataset
- Calcular media y desviación estándar
- Generar matriz de resultados
- Identificar mejor algoritmo por escenario
"""

import time
import statistics
import csv
import os
import sys
import pandas as pd
import numpy as np

# Importar algoritmos desde el mismo directorio
from algoritmos import (
    bubble_sort, insertion_sort, selection_sort, 
    merge_sort, quick_sort
)

class AnalizadorRendimiento:
    """Clase principal para analizar el rendimiento de algoritmos de ordenamiento."""
    
    def __init__(self):
        self.algoritmos = [
            ("Bubble Sort", bubble_sort),
            ("Insertion Sort", insertion_sort),
            ("Selection Sort", selection_sort),
            ("Merge Sort", merge_sort),
            ("Quick Sort", quick_sort)
        ]
        self.resultados_completos = []
        
    def cargar_dataset(self, nombre_archivo):
        """
        Carga un dataset desde un archivo CSV.
        
        Args:
            nombre_archivo: Ruta al archivo CSV
            
        Returns:
            list: Lista de enteros con los datos
        """
        ruta_completa = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'datasets', nombre_archivo)
        
        try:
            datos = []
            with open(ruta_completa, 'r', encoding='utf-8') as archivo:
                lector = csv.reader(archivo)
                next(lector)  # Saltar encabezado si existe
                for fila in lector:
                    if fila:  # Verificar que la fila no esté vacía
                        datos.append(int(fila[0]))
            
            print(f"✅ Dataset cargado: {nombre_archivo} ({len(datos)} elementos)")
            return datos
            
        except FileNotFoundError:
            print(f"❌ Error: No se encontró el archivo {ruta_completa}")
            return []
        except Exception as e:
            print(f"❌ Error al cargar {nombre_archivo}: {str(e)}")
            return []
    
    def medir_rendimiento_algoritmo(self, algoritmo_info, datos, num_ejecuciones=10):
        """
        Ejecuta un algoritmo múltiples veces y calcula estadísticas.
        
        Args:
            algoritmo_info: Tupla (nombre, función_algoritmo)
            datos: Lista de datos para ordenar
            num_ejecuciones: Número de veces a ejecutar
            
        Returns:
            dict: Estadísticas del rendimiento
        """
        nombre_algoritmo, funcion_algoritmo = algoritmo_info
        tiempos = []
        comparaciones = []
        
        print(f"   🔄 Ejecutando {nombre_algoritmo} ({num_ejecuciones} veces)...")
        
        for i in range(num_ejecuciones):
            # Crear copia de los datos para cada ejecución
            datos_copia = datos.copy()
            
            # Medir tiempo de ejecución
            inicio = time.perf_counter()
            resultado, comps = funcion_algoritmo(datos_copia)
            fin = time.perf_counter()
            
            tiempo_ejecucion = fin - inicio
            tiempos.append(tiempo_ejecucion)
            comparaciones.append(comps)
            
            # Verificar que el resultado esté ordenado
            if not self.verificar_ordenamiento(resultado):
                print(f"      ⚠️  Advertencia: El resultado de la ejecución {i+1} no está ordenado")
        
        # Calcular estadísticas
        estadisticas = {
            'algoritmo': nombre_algoritmo,
            'tamaño_datos': len(datos),
            'tiempo_promedio': statistics.mean(tiempos),
            'tiempo_desviacion': statistics.stdev(tiempos) if len(tiempos) > 1 else 0,
            'tiempo_minimo': min(tiempos),
            'tiempo_maximo': max(tiempos),
            'comparaciones_promedio': statistics.mean(comparaciones),
            'comparaciones_desviacion': statistics.stdev(comparaciones) if len(comparaciones) > 1 else 0,
            'comparaciones_minimo': min(comparaciones),
            'comparaciones_maximo': max(comparaciones),
            'num_ejecuciones': num_ejecuciones
        }
        
        # Mostrar resumen de la ejecución
        print(f"      ✅ Tiempo: {estadisticas['tiempo_promedio']:.6f}s ± {estadisticas['tiempo_desviacion']:.6f}s")
        print(f"      ✅ Comparaciones: {estadisticas['comparaciones_promedio']:.0f} ± {estadisticas['comparaciones_desviacion']:.0f}")
        
        return estadisticas
    
    def verificar_ordenamiento(self, lista):
        """Verifica si una lista está ordenada correctamente."""
        return all(lista[i] <= lista[i+1] for i in range(len(lista)-1))
    
    def analizar_dataset(self, nombre_dataset, tipo_distribucion, num_ejecuciones=10):
        """
        Analiza todos los algoritmos con un dataset específico.
        
        Args:
            nombre_dataset: Nombre del archivo del dataset
            tipo_distribucion: Tipo de distribución de los datos
            num_ejecuciones: Número de ejecuciones por algoritmo
            
        Returns:
            list: Lista de estadísticas para cada algoritmo
        """
        print(f"\n{'='*60}")
        print(f"🔍 ANALIZANDO DATASET: {nombre_dataset}")
        print(f"📊 Tipo de distribución: {tipo_distribucion}")
        print(f"🔄 Número de ejecuciones por algoritmo: {num_ejecuciones}")
        print(f"{'='*60}")
        
        # Cargar datos
        datos = self.cargar_dataset(nombre_dataset)
        if not datos:
            return []
        
        resultados_dataset = []
        
        # Analizar cada algoritmo
        for algoritmo_info in self.algoritmos:
            try:
                stats = self.medir_rendimiento_algoritmo(algoritmo_info, datos, num_ejecuciones)
                stats['tipo_distribucion'] = tipo_distribucion
                stats['nombre_dataset'] = nombre_dataset
                resultados_dataset.append(stats)
                
            except Exception as e:
                print(f"   ❌ Error ejecutando {algoritmo_info[0]}: {str(e)}")
                continue
        
        return resultados_dataset
    
    def generar_matriz_resultados(self, resultados):
        """
        Genera una matriz de resultados organizada por algoritmo y tamaño.
        
        Args:
            resultados: Lista de todas las estadísticas
            
        Returns:
            pandas.DataFrame: Matriz de resultados
        """
        print(f"\n📋 GENERANDO MATRIZ DE RESULTADOS...")
        
        # Crear DataFrame para mejor manejo de datos
        df = pd.DataFrame(resultados)
        
        if df.empty:
            print("❌ No hay resultados para generar matriz")
            return None
        
        # Crear tabla pivote para tiempos
        matriz_tiempos = df.pivot_table(
            values='tiempo_promedio',
            index='algoritmo',
            columns=['tamaño_datos', 'tipo_distribucion'],
            aggfunc='mean'
        )
        
        # Crear tabla pivote para comparaciones
        matriz_comparaciones = df.pivot_table(
            values='comparaciones_promedio',
            index='algoritmo',
            columns=['tamaño_datos', 'tipo_distribucion'],
            aggfunc='mean'
        )
        
        print("✅ Matriz de resultados generada")
        return {
            'tiempos': matriz_tiempos,
            'comparaciones': matriz_comparaciones,
            'datos_completos': df
        }
    
    def identificar_mejores_algoritmos(self, resultados):
        """
        Identifica el mejor algoritmo por cada escenario.
        
        Args:
            resultados: Lista de estadísticas
            
        Returns:
            dict: Mejores algoritmos por escenario
        """
        print(f"\n🏆 IDENTIFICANDO MEJORES ALGORITMOS POR ESCENARIO...")
        
        mejores_por_escenario = {}
        
        # Agrupar por tamaño y tipo de distribución
        escenarios = {}
        for resultado in resultados:
            key = f"{resultado['tamaño_datos']}_{resultado['tipo_distribucion']}"
            if key not in escenarios:
                escenarios[key] = []
            escenarios[key].append(resultado)
        
        for escenario, stats in escenarios.items():
            # Mejor por tiempo
            mejor_tiempo = min(stats, key=lambda x: x['tiempo_promedio'])
            # Mejor por comparaciones
            mejor_comparaciones = min(stats, key=lambda x: x['comparaciones_promedio'])
            
            mejores_por_escenario[escenario] = {
                'mejor_tiempo': mejor_tiempo,
                'mejor_comparaciones': mejor_comparaciones
            }
            
            print(f"\n🎯 Escenario: {escenario}")
            print(f"   🚀 Mejor tiempo: {mejor_tiempo['algoritmo']} ({mejor_tiempo['tiempo_promedio']:.6f}s)")
            print(f"   🧮 Menos comparaciones: {mejor_comparaciones['algoritmo']} ({mejor_comparaciones['comparaciones_promedio']:.0f})")
        
        return mejores_por_escenario
    
    def guardar_resultados(self, resultados, matriz_resultados):
        """
        Guarda todos los resultados en archivos CSV.
        
        Args:
            resultados: Lista de estadísticas completas
            matriz_resultados: Diccionario con matrices de resultados
        """
        print(f"\n💾 GUARDANDO RESULTADOS...")
        
        # Crear carpeta de resultados si no existe
        carpeta_resultados = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'resultados')
        os.makedirs(carpeta_resultados, exist_ok=True)
        
        # Guardar resultados completos
        archivo_completo = os.path.join(carpeta_resultados, 'analisis_rendimiento_completo.csv')
        with open(archivo_completo, 'w', newline='', encoding='utf-8') as archivo:
            if resultados:
                campos = list(resultados[0].keys())
                writer = csv.DictWriter(archivo, fieldnames=campos)
                writer.writeheader()
                writer.writerows(resultados)
        
        print(f"✅ Resultados completos guardados en: {archivo_completo}")
        
        # Guardar matrices si existen
        if matriz_resultados and not matriz_resultados['datos_completos'].empty:
            # Matriz de tiempos
            archivo_tiempos = os.path.join(carpeta_resultados, 'matriz_tiempos.csv')
            matriz_resultados['tiempos'].to_csv(archivo_tiempos, encoding='utf-8')
            print(f"✅ Matriz de tiempos guardada en: {archivo_tiempos}")
            
            # Matriz de comparaciones
            archivo_comparaciones = os.path.join(carpeta_resultados, 'matriz_comparaciones.csv')
            matriz_resultados['comparaciones'].to_csv(archivo_comparaciones, encoding='utf-8')
            print(f"✅ Matriz de comparaciones guardada en: {archivo_comparaciones}")
    
    def ejecutar_analisis_completo(self, num_ejecuciones=10):
        """
        Ejecuta el análisis completo según las especificaciones del taller.
        
        Args:
            num_ejecuciones: Número de ejecuciones por algoritmo por dataset
        """
        print(f"🚀 INICIANDO ANÁLISIS COMPLETO DE ALGORITMOS")
        print(f"📅 Fecha: {time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"🔄 Ejecuciones por algoritmo: {num_ejecuciones}")
        print(f"{'='*80}")
        
        # Definir todos los datasets a analizar
        datasets = [
            ('gaussiana_100.csv', 'Gaussiana'),
            ('gaussiana_1000.csv', 'Gaussiana'),
            ('gaussiana_10000.csv', 'Gaussiana'),
            ('sesgada_100.csv', 'Sesgada'),
            ('sesgada_1000.csv', 'Sesgada'),
            ('sesgada_10000.csv', 'Sesgada'),
            ('uniforme_100.csv', 'Uniforme'),
            ('uniforme_1000.csv', 'Uniforme'),
            ('uniforme_10000.csv', 'Uniforme')
        ]
        
        todos_resultados = []
        
        # Analizar cada dataset
        for nombre_dataset, tipo_distribucion in datasets:
            resultados_dataset = self.analizador_dataset(nombre_dataset, tipo_distribucion, num_ejecuciones)
            todos_resultados.extend(resultados_dataset)
        
        # Procesar resultados
        if todos_resultados:
            print(f"\n📊 PROCESANDO RESULTADOS...")
            print(f"Total de experimentos realizados: {len(todos_resultados)}")
            
            # Generar matriz de resultados
            matriz_resultados = self.generar_matriz_resultados(todos_resultados)
            
            # Identificar mejores algoritmos por escenario
            mejores_algoritmos = self.identificar_mejores_algoritmos(todos_resultados)
            
            # Guardar resultados
            self.guardar_resultados(todos_resultados, matriz_resultados)
            
            # Mostrar resumen final
            self.mostrar_resumen_final(todos_resultados)
            
            return todos_resultados, matriz_resultados, mejores_algoritmos
        
        else:
            print("❌ No se pudieron obtener resultados del análisis")
            return None, None, None
    
    def analizador_dataset(self, nombre_dataset, tipo_distribucion, num_ejecuciones):
        """Método auxiliar que llama a analizar_dataset."""
        return self.analizar_dataset(nombre_dataset, tipo_distribucion, num_ejecuciones)
    
    def mostrar_resumen_final(self, resultados):
        """
        Muestra un resumen final del análisis.
        
        Args:
            resultados: Lista de todos los resultados
        """
        print(f"\n{'='*80}")
        print(f"📋 RESUMEN FINAL DEL ANÁLISIS")
        print(f"{'='*80}")
        
        df = pd.DataFrame(resultados)
        
        if not df.empty:
            print(f"🔢 Total de experimentos: {len(resultados)}")
            print(f"🧮 Algoritmos analizados: {df['algoritmo'].nunique()}")
            print(f"📊 Tipos de distribución: {', '.join(df['tipo_distribucion'].unique())}")
            print(f"📏 Tamaños de datos: {', '.join(map(str, sorted(df['tamaño_datos'].unique())))}")
            
            # Algoritmo más rápido en promedio
            algoritmo_mas_rapido = df.loc[df['tiempo_promedio'].idxmin()]
            print(f"\n🚀 Algoritmo más rápido (promedio general):")
            print(f"   {algoritmo_mas_rapido['algoritmo']} - {algoritmo_mas_rapido['tiempo_promedio']:.6f}s")
            
            # Algoritmo con menos comparaciones en promedio
            algoritmo_menos_comps = df.loc[df['comparaciones_promedio'].idxmin()]
            print(f"\n🧮 Algoritmo con menos comparaciones (promedio general):")
            print(f"   {algoritmo_menos_comps['algoritmo']} - {algoritmo_menos_comps['comparaciones_promedio']:.0f}")
        
        print(f"\n✅ ANÁLISIS COMPLETO FINALIZADO")
        print(f"📁 Revisa la carpeta 'resultados' para los archivos CSV generados")


def main():
    """Función principal para ejecutar el análisis."""
    # Crear analizador
    analizador = AnalizadorRendimiento()
    
    # Ejecutar análisis completo con 10 ejecuciones por algoritmo (según el taller)
    resultados, matriz, mejores = analizador.ejecutar_analisis_completo(num_ejecuciones=10)
    
    if resultados:
        print(f"\n🎉 ¡Análisis completado exitosamente!")
        print(f"📈 Listos para continuar con el Módulo 4 (Visualización)")
    else:
        print(f"\n❌ El análisis no se pudo completar")


if __name__ == "__main__":
    main()
