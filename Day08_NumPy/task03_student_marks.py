import numpy as np

marks = np.array([[80, 75, 90], [65, 70, 72], [95, 92, 98],
                  [78, 82, 74], [60, 68, 70]])
averages = marks.mean(axis=1)
print("Averages:", averages)
for i in np.where(averages >= 75)[0]:
    print(f"Student {i + 1}: {averages[i]:.2f}")
