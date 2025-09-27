import numpy as np
import os

def generar_datos_uniformes(cantidad, minimo=0, maximo=10000):
    return np.random.randint(minimo, maximo + 1, size=cantidad)

def generar_datos_gaussianos(cantidad, media=5000, desviacion=1500):
    datos = np.random.normal(media, desviacion, size=cantidad)
    return datos.astype(int)

def generar_datos_sesgados(cantidad, escala=2000):
    datos = np.random.exponential(scale=escala, size=cantidad)
    return datos.astype(int)

def generar_y_guardar_datasets():
    tamaños = [100, 1000, 10000]
    
    directorio_salida = "data/datasets"
    if not os.path.exists(directorio_salida):
        os.makedirs(directorio_salida)

    for tam in tamaños:
        datos_uniformes = generar_datos_uniformes(tam)
        datos_gaussianos = generar_datos_gaussianos(tam)
        datos_sesgados = generar_datos_sesgados(tam)

        ruta_uniforme = os.path.join(directorio_salida, f"uniforme_{tam}.csv")
        np.savetxt(ruta_uniforme, datos_uniformes, fmt='%d', header='valor', comments='')
        
        ruta_gaussiana = os.path.join(directorio_salida, f"gaussiana_{tam}.csv")
        np.savetxt(ruta_gaussiana, datos_gaussianos, fmt='%d', header='valor', comments='')

        ruta_sesgada = os.path.join(directorio_salida, f"sesgada_{tam}.csv")
        np.savetxt(ruta_sesgada, datos_sesgados, fmt='%d', header='valor', comments='')

if __name__ == "__main__":
    generar_y_guardar_datasets()