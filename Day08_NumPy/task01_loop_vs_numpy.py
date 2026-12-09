import time
import numpy as np

numbers = list(range(1_000_000))
start = time.perf_counter()
loop_result = [x * 2 for x in numbers]
loop_time = time.perf_counter() - start

array = np.arange(1_000_000)
start = time.perf_counter()
numpy_result = array * 2
numpy_time = time.perf_counter() - start

print(f"Python: {loop_time:.6f}s")
print(f"NumPy:  {numpy_time:.6f}s")
print("Equal:", loop_result == numpy_result.tolist())
