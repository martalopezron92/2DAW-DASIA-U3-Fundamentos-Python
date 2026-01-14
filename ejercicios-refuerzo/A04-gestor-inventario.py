from functools import reduce
# --------------------- FUNCIONES -------------------------

def agregar_producto(producto, precio, cantidad):
    inventario[producto] = {"precio": precio, "cantidad": cantidad}
    pass

def actualizar_precio(producto, precio_new):
    inventario[producto]["precio"] = precio_new
    pass

def actualizar_stock(producto, cantidad_new):
    inventario[producto]["cantidad"] = cantidad_new
    pass   

def valor_total_inventario():
    return reduce(lambda acc, val: acc + val, [inventario[clave]["precio"]*inventario[clave]["cantidad"] for clave in inventario.keys()], 0)



#------------------------------ MAIN ------------------------
inventario = {}

# Ejemplo de uso:
agregar_producto("Laptop", 899.99, 5)
agregar_producto("Mouse", 15.99, 20)
agregar_producto("Teclado", 45.50, 15)
print(valor_total_inventario())  # 5116.75

