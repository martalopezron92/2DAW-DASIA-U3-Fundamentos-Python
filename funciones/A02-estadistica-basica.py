# Opcion 1
def estadisticas(lista):
    min = lista[0]
    max = lista[0]
    pro = 0
    for valor in lista:
        pro += valor
        if valor <= min:
            min = valor
        elif valor >= max:
            max = valor
        
    pro = pro/len(lista)
    return min, max, pro

# Opcion 2
# def estadisticas(lista):
#     min = min(lista)
#     max = max(lista)
#     pro = sum(lista)/len(lista)
#     return min, max, pro


num = [12, 45, 23, 67, 34, 89, 15]
minimo, maximo, promedio = estadisticas(num)
print(f"Minimo de {num} es {minimo}")
print(f"Maximo de {num} es {maximo}")
print(f"Promedio de {num} es {promedio}")