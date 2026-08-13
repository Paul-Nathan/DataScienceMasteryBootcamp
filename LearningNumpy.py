import numpy as np


np.random.seed()

a = np.array([[1, 2, 3] , [4, 5, 6] , [7, 8, 9]])

transpose = a.T

print(f"Original matrix: \n {np.std(a)}")

print(f"Transpose matrix: \n {transpose}")