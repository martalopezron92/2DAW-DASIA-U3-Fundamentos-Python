from functools import reduce

#----------------------------- FUNCIONES -----------------------
n = 100
resultado = reduce(lambda acc, val: acc + val, map(lambda x: x**2, filter(lambda x: x % 3 == 0 or x % 5 == 0, [valor for valor in range(1, n+1)])),0)

print(resultado)