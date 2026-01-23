import numpy as np
arr = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])

print(arr[0])      # Primer elemento
print(arr[-1])     # Último elemento
print(arr[2:5])    # Elementos del índice 2 al 4
print(arr[:4])     # Primeros 4 elementos
print(arr[5:])     # Desde el índice 5 hasta el final   
print(arr[::2])    # Elementos en posiciones pares
print(arr[1::2])   # Elementos en posiciones impares
print(arr[::-1])   # Array invertido