import types

# Definicion de funciones
def fun_C_F(dato):
    return  round(dato *9/5 + 32,2)
def fun_F_C(dato):
    return  round((dato - 32)*5/9,2)
def fun_C_K(dato):
    return  round(dato + 273.15,2)
def fun_K_C(dato):
    return  round(dato - 273.15,2)
def fun_F_K(dato):
    return fun_C_K(fun_F_C(dato))
def fun_K_F(dato):
    return fun_C_F(fun_K_C(dato))

# Entrada de datos
temp = float(input("Ingrese la temperatura:"))
uni_org = input("Unidad de origen (C/F/K):").upper()
uni_des = input("Unidad de destino (C/F/K):").upper()

# # Main
conversiones = {nombre: funcion for nombre, funcion in globals().items()}
if uni_org in ("C", "F", "K") and uni_des in ("C", "F", "K"):
    if uni_org == uni_des:
        print(f"{temp}º{uni_org} = {temp}º{uni_des}")
    else:
        nombre = "fun_" + uni_org + "_" + uni_des
        dato = conversiones[nombre](temp)
        print(f"{temp}º{uni_org} = {dato}º{uni_des}")
else:
    print("Las unidades indicadas no son correctas")




