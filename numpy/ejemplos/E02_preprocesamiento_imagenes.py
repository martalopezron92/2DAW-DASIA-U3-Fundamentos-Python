# Ejemplo 1: preprocesamiento de imágenes con NumPy

import numpy as np
import matplotlib.pyplot as plt

# Simular una imagen en escala de grises (valores 0-255)
imagen = np.random.randint(0, 256, (100, 100), dtype=np.uint8)

# Normalización [0, 1]
imagen_normalizada = imagen / 255.0

# Aplicar filtro (promedio 3x3)
def filtro_promedio(img):
    resultado = np.zeros_like(img)
    for i in range(1, img.shape[0]-1):
        for j in range(1, img.shape[1]-1):
            resultado[i, j] = np.mean(img[i-1:i+2, j-1:j+2])
    return resultado

imagen_filtrada = filtro_promedio(imagen_normalizada)

print(f"Imagen original: {imagen.shape}, rango: [{imagen.min()}, {imagen.max()}]")
print(f"Normalizada: rango: [{imagen_normalizada.min():.2f}, {imagen_normalizada.max():.2f}]")

# Visualizar las imágenes
plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
plt.imshow(imagen, cmap='gray', vmin=0, vmax=255)
plt.title('Imagen Original')
plt.colorbar()

plt.subplot(1, 3, 2)
plt.imshow(imagen_normalizada, cmap='gray', vmin=0, vmax=1)
plt.title('Imagen Normalizada')
plt.colorbar()

plt.subplot(1, 3, 3)
plt.imshow(imagen_filtrada, cmap='gray', vmin=0, vmax=1)
plt.title('Imagen con Filtro Promedio')
plt.colorbar()

plt.tight_layout()
plt.show()

