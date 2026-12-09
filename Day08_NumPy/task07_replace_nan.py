import numpy as np

data = np.array([[10., np.nan, 30.], [20., 40., np.nan],
                 [np.nan, 60., 90.]])
means = np.nanmean(data, axis=0)
rows, cols = np.where(np.isnan(data))
filled = data.copy()
filled[rows, cols] = means[cols]
print("Column means:", means)
print("Filled array:\n", filled)
