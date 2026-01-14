# Clasificador de notas

nota = 7.5 # Declara una variable con la nota a clasificar

# Código para clasificar la nota
if nota < 5:
    print("Suspenso")
elif 5 <= nota <= 6.9:
    print("Aprobado")
elif 7 <= nota <= 8.9:
    print("Notable")
else:
    print("Sobresaliente")