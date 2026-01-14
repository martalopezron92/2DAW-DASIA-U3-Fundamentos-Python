## Ejemplo 4: análisis de ventas

import numpy as np

# Datos de ventas: 4 productos, 3 meses
# Filas = productos, Columnas = meses (Enero, Febrero, Marzo)
ventas = np.array([
    [120, 135, 150],  # Producto A
    [80,  95,  110],  # Producto B
    [200, 180, 210],  # Producto C
    [50,  60,  55]    # Producto D
])

print("Matriz de ventas:")
print(ventas)

# 1. Ventas totales por producto (suma por fila)
ventas_por_producto = np.sum(ventas, axis=1)
print(f"\nVentas totales por producto: {ventas_por_producto}")
# [405 285 590 165]

# 2. Ventas totales por mes (suma por columna)
ventas_por_mes = np.sum(ventas, axis=0)
print(f"Ventas totales por mes: {ventas_por_mes}")
# [450 470 525]

# 3. Producto con mayores ventas
idx_mejor = np.argmax(ventas_por_producto)
print(f"Mejor producto: Producto {'ABCD'[idx_mejor]} con {ventas_por_producto[idx_mejor]} ventas")

# 4. Crecimiento de ventas (% entre marzo y enero)
crecimiento = ((ventas[:, 2] - ventas[:, 0]) / ventas[:, 0]) * 100
print(f"\nCrecimiento por producto (%): {np.round(crecimiento, 2)}")
# [25.   37.5   5.   10. ]

# 5. Productos que superan el promedio general
promedio_general = np.mean(ventas)
productos_sobre_promedio = ventas > promedio_general
print(f"\nPromedio general de ventas: {promedio_general:.2f}")
print("Productos sobre el promedio:")
print(productos_sobre_promedio)

# 6. Aplicar descuento del 10% a productos con ventas < 100
ventas_con_descuento = ventas.copy()
mascara_bajo_rendimiento = ventas < 100
ventas_con_descuento[mascara_bajo_rendimiento] *= 0.9
print(f"\nVentas ajustadas con descuento:\n{ventas_con_descuento}")