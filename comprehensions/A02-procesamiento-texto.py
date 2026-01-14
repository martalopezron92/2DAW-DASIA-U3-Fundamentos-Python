# Dada esta lista de palabras:
palabras = ["Python", "JavaScript", "IA", "Desarrollo", "Web", "Backend"]

# Usa comprehensions para:
# 1. Crear lista con la longitud de cada palabra
# 2. Filtrar solo palabras con más de 5 caracteres
# 3. Crear diccionario {palabra: longitud} solo para palabras largas (>6 chars)
listas = [[letra for letra in palabra] for palabra in palabras if len(palabra) > 5]
print(listas)
dict = [{palabra: len(palabra)} for palabra in palabras if len(palabra) > 6]
print(dict)