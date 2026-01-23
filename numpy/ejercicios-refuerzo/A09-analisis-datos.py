import numpy as np

np.random.seed(42)  # Para reproducibilidad

# a) Crear datos de sensores (10 sensores, 24 horas)
datos_sensores = np.random.uniform(15, 35, (10, 24))
print("Datos de sensores:")
print(datos_sensores)   

# b) Estadísticas por sensor
medias_sensores = np.mean(datos_sensores, axis=1)
medianas_sensores = np.median(datos_sensores, axis=1) 
desviaciones_sensores = np.std(datos_sensores, axis=1)

print("Medias por sensor:")
print(medias_sensores)  
print("Medianes por sensor:")
print(medianas_sensores)
print("Desviaciones estándar por sensor:")
print(desviaciones_sensores)

# c) Temperatura media por hora
medias_horas = np.mean(datos_sensores, axis=0)
print("Temperatura media por hora:")
print(medias_horas)


# d) Horas críticas (>25°C) 
mascara_horas_criticas= medias_horas > 25
print(mascara_horas_criticas)
horas_criticas = np.arange(1, datos_sensores.shape[1]+1)[mascara_horas_criticas]
print("Horas del día con temperaturas > 25°C por hora:")    
print(horas_criticas) 

# e) Sensor más estable
sensor_estable = np.argmin(desviaciones_sensores)
print("Sensor más estable (menos variable):")       
print(sensor_estable)


# f) Sensor más variable
sensor_variable = np.argmax(desviaciones_sensores)
print("Sensor más variable (más variable):")   
print(sensor_variable)  


# g) Matriz de alertas
alertas = np.where(datos_sensores > 32, True, False)
print("Matriz de alertas:")
print(alertas) 

# h) Alertas por sensor
alertas_por_sensor = np.sum(alertas, axis=1)
print("Número de alertas por sensor:")  
print(alertas_por_sensor)   

# i) Normalización Min-Max por sensor
minimos = np.min(datos_sensores, axis=1).reshape(-1, 1)
maximos = np.max(datos_sensores, axis=1).reshape(-1, 1)
datos_normalizados = (datos_sensores - minimos) / (maximos - minimos)
print("Datos normalizados por sensor:")     
print(datos_normalizados)     

# j) Rango horario (max-min por hora)
max_horas = np.max(datos_sensores, axis=0)
min_horas = np.min(datos_sensores, axis=0)
rango_horas = max_horas - min_horas
print("Rango horario (max-min por hora):")  
print(rango_horas)
