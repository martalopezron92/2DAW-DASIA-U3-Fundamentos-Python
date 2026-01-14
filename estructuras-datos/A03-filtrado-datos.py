# Dada esta lista de temperaturas:
tmp = [18, 22, 19, 25, 30, 17, 28, 24]

# 1. Obtén solo las temperaturas mayores a 20
tmp_myr_20 = []
for t in tmp:
    if t > 20:
        tmp_myr_20.append(t)
print(tmp_myr_20)
# 2. Crea un diccionario donde la clave sea el índice y el valor la temperatura
tmp_dict = {}
for i in range(len(tmp)):
    tmp_dict[i] = tmp[i]
print(tmp_dict)
# 3. Usa slicing para obtener las 3 primeras temperaturas
tmp_3 = tmp[:3]
print(tmp_3)