# ==========================================
# FUNDAMENTOS DE PROGRAMACION
# FASE 5 - EVALUACION FINAL POA
# PROBLEMA 3 - CONTROL DE INVENTARIOS
# Estudiante: Juan Camilo Caicedo Lote
# ==========================================


# 1. MATRIZ DE INVENTARIO

inventario = [
    ["A001", "Camisa Casual", 12, 15],
    ["A002", "Pantalón Denim", 4, 8],
    ["A003", "Chaqueta Lona", 8, 8],
    ["A004", "Zapatos Deportivos", 15, 12],
    ["A005", "Gorra", 2, 3],
]


# 2. FUNCION PARA CALCULAR PEDIDOS

def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual

    return 0


# 3. FUNCION PARA CALCULAR PRIORIDAD

def calcular_prioridad(stock_actual, stock_minimo):

    if stock_actual >= stock_minimo:
        return "No requiere pedido"

    if stock_actual < 5:
        return "Alta"

    elif stock_actual < 10:
        return "Media"

    else:
        return "Baja"


# 4. ENCABEZADO DEL PROGRAMA

print("========================================")
print("       SISTEMA DE INVENTARIOS")
print("       CONTROL DE REABASTECIMIENTO")
print("========================================")


# 5. VARIABLES DE CONTROL

total_articulos = 0
articulos_reabastecer = 0
total_unidades = 0


# 6. RECORRER EL INVENTARIO

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    prioridad = calcular_prioridad(stock_actual, stock_minimo)

    total_articulos += 1

    if cantidad > 0:
        articulos_reabastecer += 1
        total_unidades += cantidad

    print("\nCódigo:", codigo)
    print("Producto:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad)
    print("Prioridad:", prioridad)

    print("----------------------------------------")


# 7. RESUMEN GENERAL

print("\n========== RESUMEN GENERAL ==========")

print("Total de artículos:", total_articulos)

print("Artículos que requieren pedido:",
      articulos_reabastecer)

print("Total de unidades a solicitar:",
      total_unidades)

print("=====================================")
