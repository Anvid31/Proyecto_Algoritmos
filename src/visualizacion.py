"""
MÓDULO 4 - VISUALIZACIÓN
Sistema completo de visualización para análisis de algoritmos

Requisitos del taller:
- Crear gráfica líneas: Tiempo vs Tamaño
- Generar heatmap de rendimiento
- Visualizar distribución de datos
- Exportar gráficas en PNG alta resolución
"""

import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import seaborn as sns
import pandas as pd
import numpy as np
import csv
import os
from datetime import datetime

# Configurar estilo de gráficas
plt.style.use('default')
sns.set_palette("husl")

class VisualizadorAlgoritmos:
    """Clase principal para generar todas las visualizaciones del análisis."""
    
    def __init__(self):
        self.colores_algoritmos = {
            'Bubble Sort': '#FF6B6B',
            'Insertion Sort': '#4ECDC4', 
            'Selection Sort': '#45B7D1',
            'Merge Sort': '#96CEB4',
            'Quick Sort': '#FECA57',
            'Heap Sort': '#FF9FF3'
        }
        
        self.colores_distribuciones = {
            'Uniforme': '#3498DB',
            'Gaussiana': '#E74C3C', 
            'Sesgada': '#2ECC71'
        }
        
        # Crear carpeta de gráficas si no existe
        self.carpeta_graficas = os.path.join('..', 'graficas')
        os.makedirs(self.carpeta_graficas, exist_ok=True)
        
        print(f"📁 Carpeta de gráficas: {os.path.abspath(self.carpeta_graficas)}")
    
    def cargar_resultados_analisis(self, archivo_resultados=None):
        """
        Carga los resultados del análisis desde un archivo CSV.
        
        Args:
            archivo_resultados: Ruta al archivo de resultados
            
        Returns:
            pandas.DataFrame: DataFrame con los resultados
        """
        if archivo_resultados is None:
            archivo_resultados = os.path.join('..', 'resultados', 'analisis_rendimiento_completo.csv')
        
        try:
            df = pd.read_csv(archivo_resultados, encoding='utf-8')
            print(f"✅ Resultados cargados: {len(df)} registros desde {archivo_resultados}")
            return df
        except FileNotFoundError:
            print(f"❌ No se encontró el archivo de resultados: {archivo_resultados}")
            print("💡 Ejecuta primero el análisis con: python analisis.py")
            return None
        except Exception as e:
            print(f"❌ Error al cargar resultados: {str(e)}")
            return None
    
    def cargar_dataset(self, nombre_archivo):
        """
        Carga un dataset para visualizar su distribución.
        
        Args:
            nombre_archivo: Nombre del archivo del dataset
            
        Returns:
            list: Lista con los datos del dataset
        """
        ruta_completa = os.path.join('..', 'data', 'datasets', nombre_archivo)
        
        try:
            datos = []
            with open(ruta_completa, 'r', encoding='utf-8') as archivo:
                lector = csv.reader(archivo)
                next(lector)  # Saltar encabezado si existe
                for fila in lector:
                    if fila:
                        datos.append(int(fila[0]))
            return datos
        except Exception as e:
            print(f"❌ Error al cargar dataset {nombre_archivo}: {str(e)}")
            return []
    
    def grafica_tiempo_vs_tamaño(self, df):
        """
        Crea gráfica de líneas: Tiempo vs Tamaño de datos.
        
        Args:
            df: DataFrame con los resultados del análisis
        """
        print("\n📈 Generando gráfica: Tiempo vs Tamaño...")
        
        fig, axes = plt.subplots(1, 3, figsize=(20, 6))
        fig.suptitle('Análisis de Rendimiento: Tiempo vs Tamaño de Datos', fontsize=16, fontweight='bold')
        
        distribuciones = ['Uniforme', 'Gaussiana', 'Sesgada']
        
        for idx, distribucion in enumerate(distribuciones):
            ax = axes[idx]
            
            # Filtrar datos por distribución
            datos_dist = df[df['tipo_distribucion'] == distribucion]
            
            # Crear gráfica de líneas para cada algoritmo
            for algoritmo in datos_dist['algoritmo'].unique():
                datos_alg = datos_dist[datos_dist['algoritmo'] == algoritmo]
                datos_alg = datos_alg.sort_values('tamaño_datos')
                
                ax.plot(datos_alg['tamaño_datos'], datos_alg['tiempo_promedio'], 
                       marker='o', linewidth=2, markersize=6,
                       label=algoritmo, color=self.colores_algoritmos.get(algoritmo, 'gray'))
            
            ax.set_xlabel('Tamaño de Datos', fontsize=12)
            ax.set_ylabel('Tiempo Promedio (segundos)', fontsize=12)
            ax.set_title(f'Distribución {distribucion}', fontsize=14, fontweight='bold')
            ax.legend(loc='upper left', fontsize=10)
            ax.grid(True, alpha=0.3)
            ax.set_xscale('log')
            ax.set_yscale('log')
        
        plt.tight_layout()
        
        # Guardar en alta resolución
        archivo_salida = os.path.join(self.carpeta_graficas, 'tiempo_vs_tamaño.png')
        plt.savefig(archivo_salida, dpi=300, bbox_inches='tight', facecolor='white')
        print(f"✅ Gráfica guardada: {archivo_salida}")
        
        plt.show()
        plt.close()
    
    def grafica_comparaciones_vs_tamaño(self, df):
        """
        Crea gráfica de líneas: Comparaciones vs Tamaño de datos.
        
        Args:
            df: DataFrame con los resultados del análisis
        """
        print("\n🧮 Generando gráfica: Comparaciones vs Tamaño...")
        
        fig, axes = plt.subplots(1, 3, figsize=(20, 6))
        fig.suptitle('Análisis de Complejidad: Comparaciones vs Tamaño de Datos', fontsize=16, fontweight='bold')
        
        distribuciones = ['Uniforme', 'Gaussiana', 'Sesgada']
        
        for idx, distribucion in enumerate(distribuciones):
            ax = axes[idx]
            
            # Filtrar datos por distribución
            datos_dist = df[df['tipo_distribucion'] == distribucion]
            
            # Crear gráfica de líneas para cada algoritmo
            for algoritmo in datos_dist['algoritmo'].unique():
                datos_alg = datos_dist[datos_dist['algoritmo'] == algoritmo]
                datos_alg = datos_alg.sort_values('tamaño_datos')
                
                ax.plot(datos_alg['tamaño_datos'], datos_alg['comparaciones_promedio'], 
                       marker='s', linewidth=2, markersize=6,
                       label=algoritmo, color=self.colores_algoritmos.get(algoritmo, 'gray'))
            
            ax.set_xlabel('Tamaño de Datos', fontsize=12)
            ax.set_ylabel('Comparaciones Promedio', fontsize=12)
            ax.set_title(f'Distribución {distribucion}', fontsize=14, fontweight='bold')
            ax.legend(loc='upper left', fontsize=10)
            ax.grid(True, alpha=0.3)
            ax.set_xscale('log')
            ax.set_yscale('log')
        
        plt.tight_layout()
        
        # Guardar en alta resolución
        archivo_salida = os.path.join(self.carpeta_graficas, 'comparaciones_vs_tamaño.png')
        plt.savefig(archivo_salida, dpi=300, bbox_inches='tight', facecolor='white')
        print(f"✅ Gráfica guardada: {archivo_salida}")
        
        plt.show()
        plt.close()
    
    def heatmap_rendimiento(self, df):
        """
        Genera heatmap de rendimiento de algoritmos.
        
        Args:
            df: DataFrame con los resultados del análisis
        """
        print("\n🔥 Generando heatmap de rendimiento...")
        
        # Crear heatmaps separados para tiempo y comparaciones
        fig, axes = plt.subplots(2, 1, figsize=(14, 12))
        
        # Preparar datos para heatmap de tiempos
        pivot_tiempo = df.pivot_table(
            values='tiempo_promedio',
            index='algoritmo',
            columns=['tamaño_datos', 'tipo_distribucion'],
            aggfunc='mean'
        )
        
        # Preparar datos para heatmap de comparaciones
        pivot_comparaciones = df.pivot_table(
            values='comparaciones_promedio',
            index='algoritmo',
            columns=['tamaño_datos', 'tipo_distribucion'],
            aggfunc='mean'
        )
        
        # Heatmap de tiempos
        sns.heatmap(pivot_tiempo, annot=True, fmt='.4f', cmap='YlOrRd', 
                   ax=axes[0], cbar_kws={'label': 'Tiempo (segundos)'})
        axes[0].set_title('Heatmap de Rendimiento: Tiempo de Ejecución', fontsize=14, fontweight='bold')
        axes[0].set_ylabel('Algoritmos', fontsize=12)
        
        # Heatmap de comparaciones
        sns.heatmap(pivot_comparaciones, annot=True, fmt='.0f', cmap='Blues',
                   ax=axes[1], cbar_kws={'label': 'Comparaciones'})
        axes[1].set_title('Heatmap de Complejidad: Número de Comparaciones', fontsize=14, fontweight='bold')
        axes[1].set_ylabel('Algoritmos', fontsize=12)
        axes[1].set_xlabel('(Tamaño, Distribución)', fontsize=12)
        
        plt.tight_layout()
        
        # Guardar en alta resolución
        archivo_salida = os.path.join(self.carpeta_graficas, 'heatmap_rendimiento.png')
        plt.savefig(archivo_salida, dpi=300, bbox_inches='tight', facecolor='white')
        print(f"✅ Heatmap guardado: {archivo_salida}")
        
        plt.show()
        plt.close()
    
    def visualizar_distribuciones_datos(self):
        """
        Visualiza las distribuciones de los diferentes tipos de datos.
        """
        print("\n📊 Generando visualización de distribuciones de datos...")
        
        # Datasets a visualizar
        datasets = [
            ('uniforme_1000.csv', 'Uniforme'),
            ('gaussiana_1000.csv', 'Gaussiana'),
            ('sesgada_1000.csv', 'Sesgada')
        ]
        
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        fig.suptitle('Análisis de Distribuciones de Datos (1000 elementos)', fontsize=16, fontweight='bold')
        
        for idx, (archivo, tipo) in enumerate(datasets):
            datos = self.cargar_dataset(archivo)
            
            if not datos:
                continue
            
            color = self.colores_distribuciones.get(tipo, 'gray')
            
            # Histograma
            axes[0, idx].hist(datos, bins=30, alpha=0.7, color=color, edgecolor='black')
            axes[0, idx].set_title(f'Histograma - {tipo}', fontsize=12, fontweight='bold')
            axes[0, idx].set_xlabel('Valor', fontsize=10)
            axes[0, idx].set_ylabel('Frecuencia', fontsize=10)
            axes[0, idx].grid(True, alpha=0.3)
            
            # Box plot
            axes[1, idx].boxplot(datos, patch_artist=True, 
                               boxprops=dict(facecolor=color, alpha=0.7))
            axes[1, idx].set_title(f'Box Plot - {tipo}', fontsize=12, fontweight='bold')
            axes[1, idx].set_ylabel('Valor', fontsize=10)
            axes[1, idx].grid(True, alpha=0.3)
            
            # Añadir estadísticas
            media = np.mean(datos)
            mediana = np.median(datos)
            desviacion = np.std(datos)
            
            axes[0, idx].axvline(media, color='red', linestyle='--', linewidth=2, label=f'Media: {media:.1f}')
            axes[0, idx].axvline(mediana, color='blue', linestyle='--', linewidth=2, label=f'Mediana: {mediana:.1f}')
            axes[0, idx].legend(fontsize=8)
            
            # Texto con estadísticas
            stats_text = f'μ={media:.1f}\nσ={desviacion:.1f}\nMed={mediana:.1f}'
            axes[1, idx].text(0.02, 0.98, stats_text, transform=axes[1, idx].transAxes,
                            verticalalignment='top', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
        
        plt.tight_layout()
        
        # Guardar en alta resolución
        archivo_salida = os.path.join(self.carpeta_graficas, 'distribuciones_datos.png')
        plt.savefig(archivo_salida, dpi=300, bbox_inches='tight', facecolor='white')
        print(f"✅ Gráfica de distribuciones guardada: {archivo_salida}")
        
        plt.show()
        plt.close()
    
    def grafica_ranking_rendimiento(self, df):
        """
        Crea gráfica de barras con ranking de rendimiento.
        
        Args:
            df: DataFrame con los resultados del análisis
        """
        print("\n🏆 Generando gráfica de ranking de rendimiento...")
        
        fig, axes = plt.subplots(1, 2, figsize=(16, 8))
        fig.suptitle('Ranking de Rendimiento por Algoritmo', fontsize=16, fontweight='bold')
        
        # Calcular promedios generales por algoritmo
        ranking_tiempo = df.groupby('algoritmo')['tiempo_promedio'].mean().sort_values()
        ranking_comparaciones = df.groupby('algoritmo')['comparaciones_promedio'].mean().sort_values()
        
        # Gráfica de barras para tiempos
        colores_tiempo = [self.colores_algoritmos.get(alg, 'gray') for alg in ranking_tiempo.index]
        bars1 = axes[0].bar(range(len(ranking_tiempo)), ranking_tiempo.values, color=colores_tiempo)
        axes[0].set_title('Ranking por Tiempo Promedio', fontsize=14, fontweight='bold')
        axes[0].set_xlabel('Algoritmos', fontsize=12)
        axes[0].set_ylabel('Tiempo Promedio (segundos)', fontsize=12)
        axes[0].set_xticks(range(len(ranking_tiempo)))
        axes[0].set_xticklabels(ranking_tiempo.index, rotation=45, ha='right')
        axes[0].set_yscale('log')
        axes[0].grid(True, alpha=0.3)
        
        # Añadir valores en las barras
        for i, (bar, val) in enumerate(zip(bars1, ranking_tiempo.values)):
            axes[0].text(bar.get_x() + bar.get_width()/2, val*1.1, f'{val:.4f}s',
                        ha='center', va='bottom', fontsize=9)
        
        # Gráfica de barras para comparaciones
        colores_comps = [self.colores_algoritmos.get(alg, 'gray') for alg in ranking_comparaciones.index]
        bars2 = axes[1].bar(range(len(ranking_comparaciones)), ranking_comparaciones.values, color=colores_comps)
        axes[1].set_title('Ranking por Comparaciones Promedio', fontsize=14, fontweight='bold')
        axes[1].set_xlabel('Algoritmos', fontsize=12)
        axes[1].set_ylabel('Comparaciones Promedio', fontsize=12)
        axes[1].set_xticks(range(len(ranking_comparaciones)))
        axes[1].set_xticklabels(ranking_comparaciones.index, rotation=45, ha='right')
        axes[1].set_yscale('log')
        axes[1].grid(True, alpha=0.3)
        
        # Añadir valores en las barras
        for i, (bar, val) in enumerate(zip(bars2, ranking_comparaciones.values)):
            axes[1].text(bar.get_x() + bar.get_width()/2, val*1.1, f'{val:.0f}',
                        ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        
        # Guardar en alta resolución
        archivo_salida = os.path.join(self.carpeta_graficas, 'ranking_rendimiento.png')
        plt.savefig(archivo_salida, dpi=300, bbox_inches='tight', facecolor='white')
        print(f"✅ Gráfica de ranking guardada: {archivo_salida}")
        
        plt.show()
        plt.close()
    
    def dashboard_completo(self, df):
        """
        Crea un dashboard completo con múltiples métricas.
        
        Args:
            df: DataFrame con los resultados del análisis
        """
        print("\n📋 Generando dashboard completo...")
        
        fig = plt.figure(figsize=(20, 16))
        fig.suptitle('Dashboard Completo - Análisis de Algoritmos de Ordenamiento', 
                    fontsize=20, fontweight='bold', y=0.98)
        
        # Crear grid de subplots
        gs = fig.add_gridspec(4, 3, hspace=0.3, wspace=0.3)
        
        # 1. Tiempo vs Tamaño (simplificado)
        ax1 = fig.add_subplot(gs[0, :])
        for algoritmo in df['algoritmo'].unique():
            datos_alg = df[df['algoritmo'] == algoritmo]
            datos_promedio = datos_alg.groupby('tamaño_datos')['tiempo_promedio'].mean()
            ax1.plot(datos_promedio.index, datos_promedio.values, 
                    marker='o', label=algoritmo, linewidth=2)
        ax1.set_title('Tiempo de Ejecución vs Tamaño de Datos', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Tamaño de Datos')
        ax1.set_ylabel('Tiempo (segundos)')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        ax1.set_xscale('log')
        ax1.set_yscale('log')
        
        # 2. Heatmap de tiempos (simplificado)
        ax2 = fig.add_subplot(gs[1, :2])
        pivot_simple = df.groupby(['algoritmo', 'tamaño_datos'])['tiempo_promedio'].mean().unstack()
        sns.heatmap(pivot_simple, annot=True, fmt='.4f', cmap='YlOrRd', ax=ax2)
        ax2.set_title('Heatmap de Tiempos', fontsize=14, fontweight='bold')
        
        # 3. Ranking de algoritmos
        ax3 = fig.add_subplot(gs[1, 2])
        ranking = df.groupby('algoritmo')['tiempo_promedio'].mean().sort_values()
        ax3.barh(range(len(ranking)), ranking.values)
        ax3.set_yticks(range(len(ranking)))
        ax3.set_yticklabels(ranking.index)
        ax3.set_title('Ranking Tiempos', fontsize=12, fontweight='bold')
        ax3.set_xlabel('Tiempo (s)')
        
        # 4. Distribución por tipo de datos
        ax4 = fig.add_subplot(gs[2, 0])
        tiempo_por_dist = df.groupby('tipo_distribucion')['tiempo_promedio'].mean()
        colors = [self.colores_distribuciones.get(dist, 'gray') for dist in tiempo_por_dist.index]
        ax4.pie(tiempo_por_dist.values, labels=tiempo_por_dist.index, autopct='%1.1f%%',
               colors=colors)
        ax4.set_title('Tiempo por Distribución', fontsize=12, fontweight='bold')
        
        # 5. Comparaciones por algoritmo
        ax5 = fig.add_subplot(gs[2, 1])
        comp_por_alg = df.groupby('algoritmo')['comparaciones_promedio'].mean()
        ax5.bar(range(len(comp_por_alg)), comp_por_alg.values)
        ax5.set_xticks(range(len(comp_por_alg)))
        ax5.set_xticklabels(comp_por_alg.index, rotation=45, ha='right')
        ax5.set_title('Comparaciones por Algoritmo', fontsize=12, fontweight='bold')
        ax5.set_yscale('log')
        
        # 6. Eficiencia por tamaño
        ax6 = fig.add_subplot(gs[2, 2])
        eficiencia_por_tamaño = df.groupby('tamaño_datos')['tiempo_promedio'].mean()
        ax6.plot(eficiencia_por_tamaño.index, eficiencia_por_tamaño.values, 'o-', linewidth=2)
        ax6.set_title('Eficiencia por Tamaño', fontsize=12, fontweight='bold')
        ax6.set_xlabel('Tamaño')
        ax6.set_ylabel('Tiempo (s)')
        ax6.set_xscale('log')
        ax6.set_yscale('log')
        ax6.grid(True, alpha=0.3)
        
        # 7. Información del análisis
        ax7 = fig.add_subplot(gs[3, :])
        ax7.axis('off')
        
        # Estadísticas generales
        total_experimentos = len(df)
        algoritmos_analizados = df['algoritmo'].nunique()
        tiempo_total_analisis = df['tiempo_promedio'].sum()
        mejor_algoritmo = df.loc[df['tiempo_promedio'].idxmin(), 'algoritmo']
        
        info_text = f"""
        📊 ESTADÍSTICAS DEL ANÁLISIS
        Total de experimentos: {total_experimentos}
        Algoritmos analizados: {algoritmos_analizados}
        Tiempo total simulado: {tiempo_total_analisis:.4f} segundos
        Mejor algoritmo promedio: {mejor_algoritmo}
        Fecha de análisis: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
        """
        
        ax7.text(0.1, 0.5, info_text, transform=ax7.transAxes, fontsize=12,
                verticalalignment='center', bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.3))
        
        # Guardar en alta resolución
        archivo_salida = os.path.join(self.carpeta_graficas, 'dashboard_completo.png')
        plt.savefig(archivo_salida, dpi=300, bbox_inches='tight', facecolor='white')
        print(f"✅ Dashboard completo guardado: {archivo_salida}")
        
        plt.show()
        plt.close()
    
    def generar_todas_visualizaciones(self):
        """
        Genera todas las visualizaciones requeridas por el taller.
        """
        print("🎨 INICIANDO GENERACIÓN DE VISUALIZACIONES")
        print("=" * 60)
        
        # Cargar resultados del análisis
        df = self.cargar_resultados_analisis()
        
        if df is None or df.empty:
            print("❌ No se pueden generar visualizaciones sin datos del análisis")
            return
        
        print(f"📊 Datos cargados: {len(df)} registros")
        print(f"🧮 Algoritmos: {list(df['algoritmo'].unique())}")
        print(f"📏 Tamaños: {sorted(df['tamaño_datos'].unique())}")
        print(f"📊 Distribuciones: {list(df['tipo_distribucion'].unique())}")
        
        try:
            # 1. Gráfica líneas: Tiempo vs Tamaño
            self.grafica_tiempo_vs_tamaño(df)
            
            # 2. Gráfica líneas: Comparaciones vs Tamaño
            self.grafica_comparaciones_vs_tamaño(df)
            
            # 3. Heatmap de rendimiento
            self.heatmap_rendimiento(df)
            
            # 4. Visualizar distribución de datos
            self.visualizar_distribuciones_datos()
            
            # 5. Ranking de rendimiento
            self.grafica_ranking_rendimiento(df)
            
            # 6. Dashboard completo
            self.dashboard_completo(df)
            
            print(f"\n✅ TODAS LAS VISUALIZACIONES GENERADAS EXITOSAMENTE")
            print(f"📁 Revisa la carpeta: {os.path.abspath(self.carpeta_graficas)}")
            print(f"🖼️  Gráficas generadas en PNG de alta resolución (300 DPI)")
            
        except Exception as e:
            print(f"❌ Error durante la generación de visualizaciones: {str(e)}")
            import traceback
            traceback.print_exc()


def main():
    """Función principal para ejecutar todas las visualizaciones."""
    
    # Verificar que matplotlib funciona
    try:
        import matplotlib
        matplotlib.use('TkAgg')  # Usar backend interactivo
    except ImportError:
        print("❌ Error: matplotlib no está instalado. Ejecuta: pip install matplotlib")
        return
    
    try:
        import seaborn
    except ImportError:
        print("❌ Error: seaborn no está instalado. Ejecuta: pip install seaborn")
        return
    
    # Crear visualizador y generar todas las gráficas
    visualizador = VisualizadorAlgoritmos()
    visualizador.generar_todas_visualizaciones()


if __name__ == "__main__":
    main()
