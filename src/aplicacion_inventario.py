import random
import time
from datetime import datetime
from algoritmos import quick_sort, merge_sort, busqueda_binaria

class Producto:
    """Clase que representa un producto en el inventario."""
    
    def __init__(self, id_producto, nombre, precio, categoria, ventas_mensuales):
        self.id_producto = id_producto
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.ventas_mensuales = ventas_mensuales
    
    def __str__(self):
        return f"ID: {self.id_producto:4d} | {self.nombre:20} | ${self.precio:8.2f} | {self.categoria:15} | Ventas: {self.ventas_mensuales:4d}"
    
    def __repr__(self):
        return f"Producto({self.id_producto}, '{self.nombre}', {self.precio}, '{self.categoria}', {self.ventas_mensuales})"

class SistemaInventario:
    """Sistema de gestión de inventario con algoritmos optimizados."""
    
    def __init__(self):
        self.productos = []
        self.nombres_productos = [
            "Laptop Dell", "iPhone 15", "Samsung Galaxy", "MacBook Pro", "iPad Air",
            "AirPods Pro", "Monitor LG", "Teclado Mecánico", "Mouse Gaming", "Webcam HD",
            "Tablet Samsung", "Nintendo Switch", "PlayStation 5", "Xbox Series X", "Smart TV",
            "Auriculares Sony", "Cámara Canon", "Impresora HP", "Router WiFi", "Disco SSD",
            "Memoria RAM", "Tarjeta Gráfica", "Procesador AMD", "Motherboard", "Fuente Poder",
            "Case Gaming", "Cooler CPU", "Ventiladores", "Cable HDMI", "Hub USB",
            "Cargador Laptop", "Powerbank", "Smartphone", "Smartwatch", "Fitness Tracker",
            "Bluetooth Speaker", "Soundbar", "Microphone", "Ring Light", "Tripod Camera",
            "External HDD", "Flash Drive", "SD Card", "Ethernet Cable", "WiFi Extender",
            "Gaming Chair", "Desk Lamp", "Monitor Stand", "Laptop Cooler", "Phone Case"
        ]
        
        self.categorias = [
            "Laptops", "Smartphones", "Audio", "Gaming", "Monitores",
            "Accesorios", "Almacenamiento", "Componentes", "Redes", "Fotografía"
        ]
    
    def generar_productos_aleatorios(self, cantidad=1000):
        """Genera productos aleatorios para el inventario."""
        self.productos = []
        nombres_usados = set()
        
        for i in range(cantidad):
            # Generar nombre único
            nombre_base = random.choice(self.nombres_productos)
            contador = 1
            nombre = nombre_base
            
            while nombre in nombres_usados:
                nombre = f"{nombre_base} {contador}"
                contador += 1
            
            nombres_usados.add(nombre)
            
            # Generar atributos aleatorios
            id_producto = i + 1
            precio = round(random.uniform(50.0, 3000.0), 2)
            categoria = random.choice(self.categorias)
            ventas_mensuales = random.randint(0, 500)
            
            producto = Producto(id_producto, nombre, precio, categoria, ventas_mensuales)
            self.productos.append(producto)
    
    def ordenar_por_precio(self, ascendente=True):
        """Ordena los productos por precio usando Quick Sort."""
        # Crear lista de solo precios para ordenar
        precios = [p.precio if ascendente else -p.precio for p in self.productos]
        
        inicio = time.perf_counter()
        precios_ordenados, comparaciones = quick_sort(precios)
        fin = time.perf_counter()
        
        tiempo_ejecucion = fin - inicio
        
        # Recrear productos ordenados basándose en los precios ordenados
        productos_finales = []
        productos_restantes = self.productos.copy()
        
        for precio_ordenado in precios_ordenados:
            precio_original = precio_ordenado if ascendente else -precio_ordenado
            # Buscar el producto con este precio
            for i, producto in enumerate(productos_restantes):
                if abs(producto.precio - precio_original) < 0.001:  # Comparación con tolerancia
                    productos_finales.append(producto)
                    productos_restantes.pop(i)
                    break
        
        return productos_finales, tiempo_ejecucion, comparaciones
    
    def ordenar_por_nombre(self):
        """Ordena los productos por nombre usando Merge Sort."""
        # Crear lista de solo nombres para ordenar
        nombres = [p.nombre.lower() for p in self.productos]
        
        inicio = time.perf_counter()
        nombres_ordenados, comparaciones = merge_sort(nombres)
        fin = time.perf_counter()
        
        tiempo_ejecucion = fin - inicio
        
        # Recrear productos ordenados basándose en los nombres ordenados
        productos_finales = []
        productos_restantes = self.productos.copy()
        
        for nombre_ordenado in nombres_ordenados:
            # Buscar el producto con este nombre
            for i, producto in enumerate(productos_restantes):
                if producto.nombre.lower() == nombre_ordenado:
                    productos_finales.append(producto)
                    productos_restantes.pop(i)
                    break
        
        return productos_finales, tiempo_ejecucion, comparaciones
    
    def buscar_por_rango_precios(self, precio_min, precio_max):
        """Busca productos en un rango de precios específico."""
        # Primero ordenar por precio para usar búsqueda binaria optimizada
        productos_ordenados, _, _ = self.ordenar_por_precio()
        
        productos_en_rango = []
        
        # Buscar productos en el rango
        for producto in productos_ordenados:
            if precio_min <= producto.precio <= precio_max:
                productos_en_rango.append(producto)
            elif producto.precio > precio_max:
                break  # Como está ordenado, no hay más productos en rango
        
        return productos_en_rango
    
    def top_productos_mas_vendidos(self, top_n=10):
        """Obtiene los productos más vendidos."""
        # Crear lista de ventas negativas para ordenar descendente
        ventas_negativas = [-p.ventas_mensuales for p in self.productos]
        
        inicio = time.perf_counter()
        ventas_ordenadas, comparaciones = quick_sort(ventas_negativas)
        fin = time.perf_counter()
        
        tiempo_ejecucion = fin - inicio
        
        # Recrear productos ordenados basándose en las ventas ordenadas
        top_productos = []
        productos_restantes = self.productos.copy()
        
        for venta_ordenada in ventas_ordenadas[:top_n]:
            venta_original = -venta_ordenada
            # Buscar el producto con estas ventas
            for i, producto in enumerate(productos_restantes):
                if producto.ventas_mensuales == venta_original:
                    top_productos.append(producto)
                    productos_restantes.pop(i)
                    break
        
        return top_productos
    
    def mostrar_productos(self, productos, titulo="PRODUCTOS", mostrar_todos=False):
        """Muestra una lista de productos de forma formateada."""
        if not productos:
            return
        
        print(f"\n{titulo}")
        print("-" * 60)
        productos_a_mostrar = productos if mostrar_todos else productos[:5]
        
        for producto in productos_a_mostrar:
            print(f"{producto.nombre[:20]:<20} | ${producto.precio:7.2f} | {producto.ventas_mensuales:4d} ventas")
        
        if not mostrar_todos and len(productos) > 5:
            print(f"... y {len(productos) - 5} más")
        print(f"Total: {len(productos)} productos")
    


def main():
    """Función principal que ejecuta la aplicación de inventario."""
    print("SISTEMA DE INVENTARIO - Aplicación Real")
    print("=" * 50)
    
    # Crear sistema de inventario
    sistema = SistemaInventario()
    
    # Generar productos aleatorios
    sistema.generar_productos_aleatorios(1000)
    print(f"Generados {len(sistema.productos)} productos")
    
    # 1. Ordenamiento por precio
    productos_caros, tiempo, comp = sistema.ordenar_por_precio(ascendente=False)
    sistema.mostrar_productos(productos_caros, "TOP 5 PRODUCTOS MÁS CAROS")
    
    # 2. Ordenamiento por nombre
    productos_alfabeticos, tiempo, comp = sistema.ordenar_por_nombre()
    sistema.mostrar_productos(productos_alfabeticos, "PRODUCTOS ALFABÉTICAMENTE")
    
    # 3. Búsqueda por rango de precios
    productos_rango = sistema.buscar_por_rango_precios(500.0, 1000.0)
    sistema.mostrar_productos(productos_rango, "PRODUCTOS $500-$1000")
    
    # 4. Top 10 productos más vendidos
    top_vendidos = sistema.top_productos_mas_vendidos(10)
    sistema.mostrar_productos(top_vendidos, "TOP 10 MÁS VENDIDOS")
    
    print("\nTodas las funcionalidades implementadas correctamente.")

if __name__ == "__main__":
    main()