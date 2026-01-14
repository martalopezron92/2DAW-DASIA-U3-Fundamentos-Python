# Dada esta lista de precios en euros:
precios_euros = [19.99, 49.99, 12.50, 99.99, 5.00] # Datos de entrada

# Usa map() para:
# 1. Convertir a dólares (multiplica por 1.1)
# 2. Redondear a 2 decimales con round()
# Imprime la lista resultante
precios_dolares = list(map(lambda x: round(x*1.1,2), precios_euros))
print(precios_dolares)