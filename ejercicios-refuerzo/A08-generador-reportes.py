from functools import reduce
# ----------------------- FUNCIONES -----------------------

def extrae_cantidad(lista):
    return list(map(lambda x: x["cantidad"], lista))

def separar_ingresos_gastos(lista):
    ingresos = list(filter(lambda x: x["tipo"] == "ingreso", lista))
    gastos = list(filter(lambda x: x["tipo"] == "gasto", lista))
    return ingresos, gastos

def balance_total(lista):
    l_ingresos, l_gastos = separar_ingresos_gastos(lista)
    ingresos = reduce(lambda acc, val: acc + val, extrae_cantidad(l_ingresos), 0)
    gastos = reduce(lambda acc, val: acc + val, extrae_cantidad(l_gastos), 0)
    return ingresos - gastos

def balance_por_categoria(lista):
    return {elemento[clave]: balance_total(list(filter(lambda x: x[clave] == valor, lista))) for elemento in lista for clave, valor in elemento.items() if clave == "categoria"}
    

# ------------------------------------ MAIN ----------------------------------
transacciones = [
    {"tipo": "ingreso", "cantidad": 1500.00, "categoria": "salario", "fecha": "2025-01-01"},
    {"tipo": "gasto", "cantidad": 50.00, "categoria": "comida", "fecha": "2025-01-02"},
    {"tipo": "gasto", "cantidad": 800.00, "categoria": "alquiler", "fecha": "2025-01-03"}
]

print(f"Cantidad: {extrae_cantidad(transacciones)}")
print(f"Balance total: {balance_total(transacciones)}")
print(f"Balance agrupado por categoria: {balance_por_categoria(transacciones)}")