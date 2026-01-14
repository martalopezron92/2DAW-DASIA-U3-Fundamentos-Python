### Ejemplo 2: Operaciones para machine learning

import numpy as np

# Simulación de dataset
np.random.seed(42)
n_muestras, n_caracteristicas = 1000, 5
X = np.random.normal(0, 1, (n_muestras, n_caracteristicas))
y = np.random.randint(0, 2, n_muestras)

print(X)  # Matriz de caracteristicas
print(y)  # Vector etiquetas

# Normalización Z-score
X_media = np.mean(X, axis=0)
print(X_media)
X_std = np.std(X, axis=0)
print(X_std)
X_normalizado = (X - X_media) / X_std
print(X_normalizado)

# División train/test (80/20)
indices = np.random.permutation(n_muestras)
print(indices)
split_idx = int(0.8 * n_muestras)
train_idx, test_idx = indices[:split_idx], indices[split_idx:]
print(train_idx)
print(test_idx)

X_train, X_test = X_normalizado[train_idx], X_normalizado[test_idx]
y_train, y_test = y[train_idx], y[test_idx]

print(f"Datos de entrenamiento: {X_train.shape}")
print(f"Datos de prueba: {X_test.shape}")
print(f"Media de X_train: {np.mean(X_train, axis=0)}")  # Debe ser ~0
print(f"Std de X_train: {np.std(X_train, axis=0)}")     # Debe ser ~1

