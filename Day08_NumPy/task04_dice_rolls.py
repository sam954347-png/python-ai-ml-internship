import numpy as np

rng = np.random.default_rng(seed=42)
rolls = rng.integers(1, 7, size=10_000)
counts = np.bincount(rolls, minlength=7)[1:]
for face, count in enumerate(counts, 1):
    print(f"Face {face}: {count}")
print("Total:", counts.sum())
