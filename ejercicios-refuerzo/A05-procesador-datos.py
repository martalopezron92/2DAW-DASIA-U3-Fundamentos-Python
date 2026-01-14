from functools import reduce

#---------------- FUNCIONES ----------------------

def añadir_estudiante(lista, nombre, edad, nota_media, asignaturas_aprobadas):
    lista.append({"nombre": nombre, "edad": edad, "nota_media":nota_media, "asignaturas_aprobadas": asignaturas_aprobadas})
    pass

def filtrar_estudiantes(lista, clave, valor):
    return list(filter(lambda x: x[clave] >= valor, lista))

def alumno_max_asignaturas_aprobadas(lista):
    max = reduce(lambda acc, val: acc if acc >= val else val, [lista[x]["asignaturas_aprobadas"] for x in range(len(lista))])
    return list(filter(lambda x: x["asignaturas_aprobadas"] == max, lista))

def edad_promedio_estudiantes(lista):
    return reduce(lambda acc, val: acc + val, [x["edad"] for x in lista], 0)/len(lista)


#---------------------- MAIN -----------------------------

estudiantes = [
    {"nombre": "Ana", "edad": 20, "nota_media": 8.5, "asignaturas_aprobadas": 12},
    {"nombre": "Carlos", "edad": 22, "nota_media": 6.2, "asignaturas_aprobadas": 9}   
]

# Añadir estudiantes
añadir_estudiante(estudiantes, "Maria", 21, 7.3, 5)
añadir_estudiante(estudiantes, "Pedro", 19, 6.7, 7)
añadir_estudiante(estudiantes, "Juan", 18, 5.6, 5)
print(f"Los estudiantes son: {estudiantes}")

# Estudiantes filtrados
print(f"Estudiantes con mas de 7 asignaturas aprobadas: {filtrar_estudiantes(estudiantes, 'asignaturas_aprobadas', 7)}")

# Estudiante con mas asignaturas aprobadas
print(f"El estudiante con mas asignaturas aprobadas es: {alumno_max_asignaturas_aprobadas(estudiantes)}")

# Edad promedio
print(f"La edad promedio de los estudiantes aprobados es: {edad_promedio_estudiantes(estudiantes)}")
