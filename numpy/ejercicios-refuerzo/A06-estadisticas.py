import numpy as np

calificaciones = np.array([
    [7.5, 8.0, 6.5, 9.0],   # Estudiante 1
    [5.0, 6.0, 5.5, 6.5],   # Estudiante 2
    [9.0, 9.5, 8.5, 10.0],  # Estudiante 3
    [6.0, 7.0, 6.5, 7.5],   # Estudiante 4
    [8.5, 8.0, 9.0, 8.5]    # Estudiante 5
])

## Tareas:
## a) Calcula la nota media de cada estudiante (media por filas).
print(np.mean(calificaciones, axis=1))

## b) Calcula la nota media de cada examen (media por columnas).
print(np.mean(calificaciones, axis=0))

## c) Encuentra la nota máxima y mínima de cada estudiante.
print(np.max(calificaciones, axis=1))
print(np.min(calificaciones, axis=1))

## d) Calcula la desviación estándar de cada examen (indica qué examen tuvo más variabilidad).
print(np.std(calificaciones, axis=0))

## e) Identifica qué estudiantes tienen una nota media ≥ 7.5 (aprobado con buena nota).
print(np.mean(calificaciones, axis=1) >= 7.5)   

## f) Encuentra el estudiante con mejor nota media (usa np.argmax).
print(np.argmax(np.mean(calificaciones, axis=1)))

## g) Encuentra el examen más difícil (el que tiene la nota media más baja).
print(np.argmin(np.mean(calificaciones, axis=0)))

##h) Crea una matriz que muestre la diferencia de cada nota respecto a la media de su examen.
medias_examen = np.mean(calificaciones, axis=0)
diferencias = calificaciones - medias_examen
print(diferencias)