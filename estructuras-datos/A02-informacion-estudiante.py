# Crea un diccionario con: nombre, edad, nota_media, asignaturas (lista)
dict = {
    "nombre": "Juan Pérez",
    "edad": 21, 
    "nota_media": 8.5,
    "asignaturas": ["DAW", "DASIA", "PROG"]
}
# Añade una nueva asignatura
dict["asignaturas"].append("ENDES")
# Incrementa la nota_media en 0.5
dict["nota_media"] += 0.5   
# Imprime solo el nombre y la nota_media
print(f"Nombre: {dict['nombre']}, Nota media: {dict['nota_media']}")
# Añade una nueva clave al diccionario
dict["curso"] = "2DAW" # Asignacion directa
dict.update({"curso":"2DAW", "IES": "Trafalgar"})
# Eliminar por clave
del dict["curso"] # Devuelve error si no existe
# dict.clear() # Elimina todas las claves
# Obtener las clave-valor del diccionario
# print(dict.items())
# # Obtener solo las claves del diccionarios
# print(dict.keys())
# # Obtener solo los valores
# print(dict.values())

for clave, valor in dict.items():
    print(f"clave: {clave}")
    print(f"valor: {valor}")


dict["nuevo"]= {"nombre": "Marta", "edad":33}
print(dict)