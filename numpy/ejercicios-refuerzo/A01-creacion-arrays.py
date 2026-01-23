import numpy as np

arr = np.arange(0,10)
arr_zeros = np.zeros((3,4))
arr_ones = np.ones((2,5))
arr_identidad = np.eye(4)

elementos = {nombre: elem for nombre, elem in globals().items()}
for nombre, elem in elementos.items():
    if isinstance(elem, np.ndarray):
        print(f"{nombre}: shape={elem.shape}, ndim={elem.ndim}, size={elem.size}, dtype={elem.dtype}")