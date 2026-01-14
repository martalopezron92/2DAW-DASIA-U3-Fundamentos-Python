from functools import reduce

# Definicion funciones
def contador_palabras(txt):
    return reduce(lambda acc, val: acc + 1 if val == " " else acc, txt, 1)

def palabra_mas_larga(txt):
    if not isinstance(txt, list):
        return reduce(lambda acc, val: acc if len(acc) >= len(val) else val, txt.split())  
    else:
        return reduce(lambda acc, val: acc if len(acc) >= len(val) else val, txt) 
       
def contador_vocales(txt):
    return {vocal: reduce(lambda acc, val: acc + 1 if val == vocal else acc, txt.lower(), 0) 
            for vocal in ["a", "e", "i", "o", "u"]}

def top_n_palabras(txt, n):
    return sorted(txt.split(), key=len, reverse = True)[:n]


# Dato de entrada:
texto = "Python es un lenguaje de programacion increible para ciencia de datos"
print(f"Numero de palabras: {contador_palabras(texto)}")
print(f"Palabra mas larga: {palabra_mas_larga(texto)}")
print(f"Vocales: {contador_vocales(texto)}")
print(f"Top 3 palabras mas largas: {top_n_palabras(texto, 3)}")



#-------------- Funciones alternativas --------------------------

# # Funcion alternativa a split()
# def lista_palabras(txt):
#     palabras = []
#     pal = ""
#     for i in list(txt):
#         if i != " ":
#             pal = pal + i
#         else:
#             palabras.append(pal)
#             pal = ""
#     palabras.append(pal)
#     return palabras

# #Funcion alternativa a sorted()
# def top_n_palabras(txt, n):
#     palabras = txt.split()
#     max_pal = []
#     for i in range(n):
#         max = palabra_mas_larga(palabras)
#         for j in range(len(palabras)):
#             if palabras[j] == max:
#                 cont = j
#         max_pal.append(max)
#         palabras.pop(cont)
#     return max_pal