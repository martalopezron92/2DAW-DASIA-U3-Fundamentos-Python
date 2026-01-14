# Temperaturas de una semana (7 das) en 3 ciudades
# Filas = ciudades (Madrid, Barcelona, Valencia)
# Columnas = dias

import numpy as np

temperaturas = np.array([
    [22, 24, 23, 25, 26, 24, 23],  # Madrid
    [19, 21, 20, 22, 23, 21, 20],  # Barcelona
    [25, 27, 26, 28, 29, 27, 26]   # Valencia
])

# TODO:
# 1. Temperatura media por ciudad
print(np.mean(temperaturas, axis=1))

# 2. Temperatura media por día
print(np.mean(temperaturas, axis=0))

# 3. Día más caluroso en cada ciudad
print(np.argmax(temperaturas, axis=1))

# 4. Ciudad con mayor temperatura registrada
max_temp = np.max(temperaturas, axis=1)
print(np.argmax(max_temp))

# 5. Días donde alguna ciudad supera los 27 grados
dias_calidos = np.any(temperaturas > 27, axis=0)
print(np.arange(1,temperaturas.shape[1]+1)[dias_calidos])