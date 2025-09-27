import time
import functools

def medir_tiempo(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        nombre_funcion = func.__name__  # Cambio: __name__ en lugar de _name_
        print(f"--- Ejecutando '{nombre_funcion}'...")
        inicio = time.perf_counter()
        
        # Ejecuta la función original
        resultado = func(*args, **kwargs)
        
        fin = time.perf_counter()
        duracion = fin - inicio
        print(f"--- '{nombre_funcion}' finalizó en {duracion:.6f} segundos.")
        return resultado
    return wrapper

def bubble_sort(arr):
    """
    Ordenamiento Burbuja.
    Devuelve la lista ordenada y el número de comparaciones.
    """
    n = len(arr)
    comparaciones = 0
    copia_arr = arr[:]
    for i in range(n):
        for j in range(0, n - i - 1):
            comparaciones += 1
            if copia_arr[j] > copia_arr[j + 1]:
                copia_arr[j], copia_arr[j + 1] = copia_arr[j + 1], copia_arr[j]
    return copia_arr, comparaciones

def insertion_sort(arr):
    """
    Ordenamiento por Inserción.
    Devuelve la lista ordenada y el número de comparaciones.
    """
    comparaciones = 0
    copia_arr = arr[:]
    for i in range(1, len(copia_arr)):
        clave = copia_arr[i]
        j = i - 1
        while j >= 0:
            comparaciones += 1
            if clave < copia_arr[j]:
                copia_arr[j + 1] = copia_arr[j]
                j -= 1
            else:
                break
        copia_arr[j + 1] = clave
    return copia_arr, comparaciones

def selection_sort(arr):
    """
    Ordenamiento por Selección.
    Devuelve la lista ordenada y el número de comparaciones.
    """
    comparaciones = 0
    copia_arr = arr[:]
    for i in range(len(copia_arr)):
        idx_minimo = i
        for j in range(i + 1, len(copia_arr)):
            comparaciones += 1
            if copia_arr[j] < copia_arr[idx_minimo]:
                idx_minimo = j
        copia_arr[i], copia_arr[idx_minimo] = copia_arr[idx_minimo], copia_arr[i]
    return copia_arr, comparaciones

def merge_sort(arr):
    """
    Ordenamiento por Fusión (Merge Sort).
    Devuelve la lista ordenada y el número de comparaciones.
    """
    comparaciones = 0
    if len(arr) > 1:
        medio = len(arr) // 2
        izquierda = arr[:medio]
        derecha = arr[medio:]

        # Llamadas recursivas
        izquierda, comps_izq = merge_sort(izquierda)
        derecha, comps_der = merge_sort(derecha)
        comparaciones += comps_izq + comps_der

        i = j = k = 0
        arr_ordenado = [0] * len(arr)

        # Fusionar las dos mitades
        while i < len(izquierda) and j < len(derecha):
            comparaciones += 1
            if izquierda[i] < derecha[j]:
                arr_ordenado[k] = izquierda[i]
                i += 1
            else:
                arr_ordenado[k] = derecha[j]
                j += 1
            k += 1

        while i < len(izquierda):
            arr_ordenado[k] = izquierda[i]
            i += 1
            k += 1
        
        while j < len(derecha):
            arr_ordenado[k] = derecha[j]
            j += 1
            k += 1
        
        return arr_ordenado, comparaciones
    
    return arr, 0

def quick_sort(arr):
    """
    Ordenamiento Rápido (Quick Sort) funcional.
    Devuelve la lista ordenada y el número de comparaciones.
    """
    if len(arr) <= 1:
        return arr, 0
    
    pivote = arr[len(arr) // 2]
    # Cada elemento se compara con el pivote una vez
    comparaciones_actuales = len(arr)

    menores = [x for x in arr if x < pivote]
    iguales = [x for x in arr if x == pivote]
    mayores = [x for x in arr if x > pivote]

    # Llamadas recursivas y suma de comparaciones
    menores_ordenados, comps_menores = quick_sort(menores)
    mayores_ordenados, comps_mayores = quick_sort(mayores)
    
    total_comparaciones = comparaciones_actuales + comps_menores + comps_mayores

    return menores_ordenados + iguales + mayores_ordenados, total_comparaciones


def busqueda_lineal(arr, objetivo):
    """
    Búsqueda lineal: recorre la lista hasta encontrar el objetivo.
    Devuelve el índice del objetivo o -1 si no se encuentra.
    """
    for i, valor in enumerate(arr):
        if valor == objetivo:
            return i
    return -1

def busqueda_binaria(arr, objetivo):
    """
    Búsqueda binaria: requiere que la lista esté ordenada.
    Devuelve el índice del objetivo o -1 si no se encuentra.
    """
    inicio, fin = 0, len(arr) - 1
    while inicio <= fin:
        medio = (inicio + fin) // 2
        if arr[medio] == objetivo:
            return medio
        elif arr[medio] < objetivo:
            inicio = medio + 1
        else:
            fin = medio - 1
    return -1

if __name__ == "__main__":
    
    datos_prueba = [64, 34, 25, 12, 22, 11, 90, 5, 55, 1]
    print(f"Lista original: {datos_prueba}\n")

    # Ejemplo de ordenamiento con Quick Sort y decorador de tiempo
    @medir_tiempo
    def probar_quicksort(datos):
        return quick_sort(datos)

    lista_ordenada, comps = probar_quicksort(datos_prueba)
    print(f"Lista ordenada con Quick Sort: {lista_ordenada}")
    print(f"Número de comparaciones: {comps}\n")

    # Ejemplo de búsqueda
    objetivo = 22
    print(f"Buscando el número {objetivo} en la lista ordenada...")
    
    # Búsqueda lineal
    indice_lineal = busqueda_lineal(lista_ordenada, objetivo)
    print(f" -> Resultado Búsqueda Lineal: El número {objetivo} está en el índice {indice_lineal}")

    # Búsqueda binaria (solo funciona en listas ordenadas)
    indice_binario = busqueda_binaria(lista_ordenada, objetivo)
    print(f" -> Resultado Búsqueda Binaria: El número {objetivo} está en el índice {indice_binario}")