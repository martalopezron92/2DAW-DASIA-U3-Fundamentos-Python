
### Ejercicio 1: Operaciones básicas (5 min)

import numpy as np

# Crea un array con los números del 1 al 10
array = np.arange(1,11)
print(array)

# Calcula: cuadrado, raz cuadrada y logaritmo natural
print(array**2)          # Cuadrado
print(np.sqrt(array))    # Raíz cuadrada 
print(np.log(array))     # Logaritmo natural

# Filtra solo los números mayores que 5
print(array[array > 5])      
   
# Calcula la media de los números pares
print(np.mean(array[array % 2 == 0]))