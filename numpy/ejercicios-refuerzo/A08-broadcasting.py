import numpy as np

# a) Aplicar descuentos diferentes a cada producto
precios = np.array([
    [10, 12, 11, 13],
    [20, 22, 21, 23],
    [15, 17, 16, 18]
])
descuentos = np.array([0.9, 0.85, 0.95])

# Broadcasting requiere shape compatible
precios_descuento_filas = precios * descuentos.reshape(-1, 1)
print("Precios con descuentos por fila:")
print(precios_descuento_filas)


# b) Normalización z-score por fila
medias_filas = np.mean(precios, axis=1)
std_filas = np.std(precios, axis=1)
precios_normalizados_filas = (precios - medias_filas.reshape(-1, 1)) / std_filas.reshape(-1, 1)                 
print("Precios normalizados por fila (z-score):")
print(precios_normalizados_filas)

# c) Broadcasting suma por fila
suma_filas = np.sum(precios, axis=1)   
precios_suma_filas = precios + suma_filas.reshape(-1, 1)    
print("Precios más suma por fila:")
print(precios_suma_filas)       

# d) Broadcasting suma por columna
suma_columnas = np.sum(precios, axis=0)
precios_suma_columnas = precios + suma_columnas         
print("Precios más suma por columna:")
print(precios_suma_columnas)



