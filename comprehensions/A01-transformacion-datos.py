# Dada esta lista de precios en euros:
precios_euros = [10.50, 25.00, 15.75, 8.99, 42.30]

# Usa list comprehension para:
# 1. Convertir a dólares (multiplicar por 1.1)
# 2. Redondear a 2 decimales
# 3. Filtrar solo precios mayores a 20 euros

precios_dolares = [round(x*1.1,2) for x in precios_euros if x > 20]
print(precios_dolares)