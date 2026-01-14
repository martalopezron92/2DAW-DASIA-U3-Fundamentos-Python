from functools import reduce

#---------------------- FUNCIONES --------------------------

def total_ventas_mes(dict):
    return {clave: sum(valor)/len(valor) for clave, valor in dict.items()}

def mes_mayores_ventas(dict):
    mes_dict = total_ventas_mes(dict)
    max = reduce(lambda acc, val: acc if acc >= val else val, [valor for valor in mes_dict.values()])
    return {clave: valor for clave, valor in mes_dict.items() if valor >= max}

def dias_ventas_superiores_promedio(dict):
    promedio = reduce(lambda acc, val: acc + val, [valor for valor in total_ventas_mes(dict).values()], 0)/len(dict.keys())
    return {clave: list(filter(lambda x: x >= promedio, valor)) for clave, valor in dict.items()}

# ------------------------ MAIN -----------------------------
ventas_mensuales = {
    "Enero": [120, 150, 200, 180, 210],
    "Febrero": [180, 190, 210, 200, 230],
    "Marzo": [150, 160, 170, 180, 190]
}

print(f"Total ventas al mes: {total_ventas_mes(ventas_mensuales)}")
print(f"Mes con mayores ventas: {mes_mayores_ventas(ventas_mensuales)}")
print(f"Dias con ventas superiores al promedio general: {dias_ventas_superiores_promedio(ventas_mensuales)}")