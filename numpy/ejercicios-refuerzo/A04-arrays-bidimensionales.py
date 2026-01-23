import numpy as np

ventas = np.array([
    [1000, 1200, 1100, 1300],  # Tienda 1
    [900, 1000, 950, 1050],     # Tienda 2
    [1500, 1600, 1550, 1700]    # Tienda 3
])

print(ventas.shape)  # Dimensiones del array
print(ventas[1,1])  # Venta de la tienda 2 en el segundo mes
print(ventas[:,2])  # Ventas del tercer mes para todas las tiendas
print(np.sum(ventas, axis=1))  # Ventas totales por tienda
print(np.sum(ventas, axis=0))  # Ventas totales por mes
print(np.mean(ventas, axis=1))  # Promedio de ventas por tienda
print(np.argmax(np.sum(ventas, axis=1)))  # Tienda con mayores ventas totales
print(np.argmin(np.sum(ventas, axis=0)))  # Mes con menores ventas totales
