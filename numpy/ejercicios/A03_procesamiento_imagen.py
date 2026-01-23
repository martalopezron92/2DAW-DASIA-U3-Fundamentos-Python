# Simular una imagen en escala de grises 5x5 (valores 0-255)
import numpy as np

imagen = np.random.randint(0, 256, size=(5, 5))

print("Imagen original:")
print(imagen)

# 1. Normalizar la imagen (valores entre 0 y 1)
imagen_normalizada = imagen / 255.0
print("Imagen normalizada:") 
print(imagen_normalizada)

# 2. Aplicar umbral: píxeles > 128 = 255, resto = 0 (binarización)

binarizada = np.where(imagen > 128, 255, 0)
print("Imagen binarizada:")
print(binarizada)

# 3. Calcular brillo promedio de la imagen
brillo_promedio = np.mean(imagen)
print(f"Brillo promedio: {brillo_promedio}")

# 4. Aumentar brillo en un 20% (sin exceder 255)
img_brillo = np.where(imagen*1.2 > 255, 255, imagen*1.2).astype(np.uint8)
print("Imagen con brillo aumentado:")               
print(img_brillo)

# 5. Invertir la imagen (negativo): nuevo_valor = 255 - valor_actual
imagen_invertida = 255 - imagen
print("Imagen invertida:")   
print(imagen_invertida)


