grupo_a = {"Ana", "Carlos", "Elena", "David", "Beatriz"}
grupo_b = {"Carlos", "Elena", "Fernando", "Gloria"}

# 1. ¿Qué estudiantes están en ambos grupos?
estudiantes_comunes = grupo_a & grupo_b 
print("Estudiantes en ambos grupos:", estudiantes_comunes)              

# 2. ¿Qué estudiantes están solo en el grupo A?
estudiantes_solo_a = grupo_a - grupo_b
print("Estudiantes en el grupo A pero no en el B:", estudiantes_solo_a) 

# 3. ¿Cuántos estudiantes hay en total (sin repetir)?
estudiantes_totales = grupo_a | grupo_b
print("Número total de estudiantes sin repetir:", len(estudiantes_totales))

# 4. Elimina duplicados de esta lista: [1, 2, 2, 3, 4, 4, 4, 5]
lista_con_duplicados = [1, 2, 2, 3, 4, 4, 4, 5]
conjunto_sin_duplicados = set(lista_con_duplicados)
print("Conjunto sin duplicados:", conjunto_sin_duplicados)

# 5. Añade un nuevo estudiante "Héctor" al grupo A

# Opcion 1: trabajar con listas
lista = list(grupo_a)
lista.append("Héctor")
grupo_a = set(lista)
print("Grupo A después de añadir a Héctor:", grupo_a)

# Opcion2: trabajar directamente con conjuntos
grupo_a = {"Ana", "Carlos", "Elena", "David", "Beatriz"}
grupo_a.add("Héctor")
print("Grupo A después de añadir a Héctor:", grupo_a)

# Opcion 3: usar union
grupo_a = {"Ana", "Carlos", "Elena", "David", "Beatriz"}
grupo_a = grupo_a | {"Héctor"}
print("Grupo A después de añadir a Héctor:", grupo_a)   

# Para eliminar un elemento, se puede usar discard o remove
grupo_a.discard("David")  # No genera error si el elemento no existe
print("Grupo A después de eliminar a David:", grupo_a)          

grupo_b.remove("Fernando")  # Genera error si el elemento no existe
print("Grupo B después de eliminar a Fernando:", grupo_b)    

# Comprobar si un estudiante está en un grupo
esta_en_a = "Elena" in grupo_a 
print("¿Elena está en el grupo A?", esta_en_a)                  