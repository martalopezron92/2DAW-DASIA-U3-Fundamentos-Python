import numpy as np

a = [1, 2, 3, 4, 5]
b = [10, 20, 30, 40, 50]

arr_a = np.array(a)
arr_b = np.array(b)

# Suma
suma = arr_a + arr_b
print("Suma:", suma)
# Resta
resta = arr_b - arr_a
print("Resta:", resta)
# Multiplicación
multiplicacion = arr_a * arr_b
print("Multiplicación:", multiplicacion)
# División
division = arr_b / arr_a
print("División:", division)
# Potenciación
potenciacion = arr_a ** 2
print("Potenciación:", potenciacion)
# Escalar arr_a por 10
print(arr_a*10) 
# Sumar 100 a cada elemento de arr_b 
print(arr_b+100)
# Raíz cuadrada de arr_a
print(np.sqrt(arr_b))  
