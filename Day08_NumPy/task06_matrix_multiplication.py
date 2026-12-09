import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
manual = np.zeros((A.shape[0], B.shape[1]), dtype=int)
for i in range(A.shape[0]):
    for j in range(B.shape[1]):
        for k in range(A.shape[1]):
            manual[i, j] += A[i, k] * B[k, j]
print("Loop result:\n", manual)
print("NumPy result:\n", A @ B)
print("Equal:", np.array_equal(manual, A @ B))
