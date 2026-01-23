import numpy as np

temperaturas = np.array([18, 22, 25, 19, 30, 15, 28, 23, 17, 31, 20, 26])

mascara_altas = temperaturas > 25
print(temperaturas[mascara_altas]) # Días con temperaturas > 25 grados
print(np.sum(mascara_altas ))  # Número de días con temperaturas > 25 grados
mascara_medias = (temperaturas >= 20) & (temperaturas <= 25)   
print(temperaturas[mascara_medias]) # Días con temperaturas entre 20 y 25 grados
print(np.where(temperaturas > 28, 28, temperaturas)) # Reemplazar temperaturas > 28 por 28
print(np.where(temperaturas < 20, "frio", np.where(temperaturas <= 25, "templado", "calor"))) # Clasificación de temperaturas