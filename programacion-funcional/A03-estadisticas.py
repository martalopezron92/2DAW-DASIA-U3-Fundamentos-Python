from functools import reduce

# Dada esta lista de ventas diarias:
ventas = [150, 200, 175, 300, 250, 180, 220]

# Usa reduce() para:
# 1. Calcular el total de ventas
total = reduce(lambda acc, valor: acc + valor, ventas, 0)
print(f"Total de ventas: {total}")

# 2. Encontrar la venta máxima (sin usar max())
maximo = reduce(lambda acc, valor: valor if valor > acc else acc, ventas)
print(f"Venta máxima: {maximo}")

# 3. Calcular el promedio (combina reduce con len())
promedio = reduce(lambda acc, valor: acc + valor, ventas, 0) / len(ventas)
print(f"Promedio de ventas: {promedio}")