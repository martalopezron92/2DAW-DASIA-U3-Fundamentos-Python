from functools import reduce

# ------------------ Definicion de funciones ---------------------
def ordenar(numeros):
    lista_numeros = numeros.copy()
    lista_ordenada = []
    while lista_numeros:
        min_val = reduce(lambda acc, val: acc if acc <= val else val, lista_numeros)
        lista_ordenada.append(min_val)
        lista_numeros.remove(min_val)
    return lista_ordenada

def calcular_moda(numeros):
    max_cont = 0
    moda = None
    for num in set(numeros):
        cont = numeros.count(num)
        if cont > max_cont:
            max_cont = cont
            moda = num
    return moda

def calcular_mediana(numeros):
    ls_ord = ordenar(numeros)
    if len(ls_ord) % 2 == 0:
        return (ls_ord[len(ls_ord)// 2 - 1] + ls_ord[len(ls_ord)// 2])/2
    else:
        return ls_ord[len(ls_ord)// 2]
   
def calcular_estadisticas(numeros):
    media = reduce(lambda acc, val: acc + val, numeros, 0)/len(numeros)
    max_val = reduce(lambda acc, val: acc if acc >= val else val, numeros)
    min_val = reduce(lambda acc, val: acc if acc <= val else val, numeros)
    var = reduce(lambda acc, val: acc + val, list(map(lambda x: (x-media)**2, numeros)), 0)/len(numeros)
    moda = calcular_moda(numeros)
    mediana = calcular_mediana(numeros)
    return {"media": media, "mediana": mediana, "moda": moda, "rango": max_val-min_val, "varianza": round(var, 2)}


# --------------------- Main ------------------------------------
datos = [23, 45, 67, 45, 89, 12, 45, 34, 56, 78] # Datos de entrada
print(ordenar(datos))
print(calcular_estadisticas(datos))

