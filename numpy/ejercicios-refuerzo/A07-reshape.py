import numpy as np

# a) Array 1-12
array_1x12 = np.arange(1, 13)

# b) Reshape a 3x4
array_3x4 = array_1x12.reshape(3, 4)
print("Array 3x4:")
print(array_3x4)

# c) Reshape a 4x3
array_4x3 = array_1x12.reshape(4, 3)
print("Array 4x3:")         
print(array_4x3)

# d) Reshape a 2x6
array_2x6 = array_1x12.reshape(2, 6)
print("Array 2x6:") 
print(array_2x6)

# e) Reshape con -1 (automático)
array_auto = array_1x12.reshape(2, -1)
print("Array 2x-1 (automático):")
print(array_auto)

# f) Transponer 3x4
array_transpuesta = array_3x4.T
print("Array transpuesta 4x3:")             
print(array_transpuesta)    

# g) Aplanar (flatten)
array_aplanado = array_3x4.flatten()
print("Array aplanado:")           
print(array_aplanado)

# h) Array 3D (2x2x3)
array_2x2x3 = array_1x12.reshape(2, 2, 3)
print("Array 3D (2x2x3):")  
print(array_2x2x3)