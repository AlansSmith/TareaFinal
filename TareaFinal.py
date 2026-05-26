# =============================================================================
# CURSO: FUNDAMENTOS DE PROGRAMACIÓN
# FASE 5 - EVALUACIÓN FINAL POA
# PROBLEMA 2: GESTIÓN DE PRECIOS DE UN MENÚ DE RESTAURANTE
# =============================================================================

# MÓDULO: Función para calcular el precio final de un producto
def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    # Lógica de Negocio: 15% de descuento si es de la categoría y supera el umbral
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        # Se mantiene el precio original si no cumple los requisitos
        precio_final = precio_base
        
    return precio_final


# =============================================================================
# DESARROLLO PRINCIPAL DEL PROGRAMA
# =============================================================================

print("=== SISTEMA DE GESTIÓN DE PRECIOS - RESTAURANTE ===")

# 1. MATRIZ: Al menos 6 productos de diversas categorías
# Estructura de cada fila: [Nombre del Producto, Categoría, Precio Base]
menu_productos = [
    ["Hamburguesa Gourmet", "Comida Rapida", 25000],
    ["Papas Fritas XL", "Comida Rapida", 12000],
    ["Lasagna de Carne", "Pasta", 19000],
    ["Espagueti Carbonara", "Pasta", 22000],
    ["Jugo Natural", "Bebidas", 7000],
    ["Cerveza Artesanal", "Bebidas", 11000]
]

# Parámetros definidos para la promoción de prueba
categoria_promocion = "Pasta"
umbral_minimo = 20000

print(f"\nPromoción objetivo para la categoría: '{categoria_promocion}'")
print(f"Aplicable a productos con precio mayor a: ${umbral_minimo}\n")

# Dibujo de la cabecera de la tabla en consola
print("-" * 75)
print(f"{'PRODUCTO':<25} | {'CATEGORÍA':<15} | {'PRECIO BASE':<12} | {'PRECIO FINAL':<12}")
print("-" * 75)

# 2. SALIDA: Procesar la matriz fila por fila y mostrar el informe
for fila_producto in menu_productos:
    nom = fila_producto[0]
    cat = fila_producto[1]
    pre_base = fila_producto[2]
    
    # Llamado al módulo pasándole el producto actual y las condiciones
    pre_final = calcular_precio_final(fila_producto, categoria_promocion, umbral_minimo)
    
    # Imprimir la línea con formato alineado y limpio
    print(f"{nom:<25} | {cat:<15} | ${pre_base:<11} | ${pre_final:<11.1f}")
    
print("-" * 75)