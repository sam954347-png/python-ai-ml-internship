import numpy as np

values = np.array([10, 20, 30, 40, 50], dtype=float)
min_max = (values - values.min()) / (values.max() - values.min())
z_score = (values - values.mean()) / values.std()
print("Original:", values)
print("Min-max:", min_max)
print("Z-score:", z_score)
