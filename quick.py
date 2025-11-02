import random
import time
import matplotlib.pyplot as plt

# Quick Sort function
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[len(arr) // 2]  
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return quick_sort(left) + middle + quick_sort(right)


sizes = [100, 500, 1000, 5000, 10000, 20000]   
times = []

for n in sizes:
    arr = [random.randint(1, 100000) for _ in range(n)]  
    start_time = time.time()
    quick_sort(arr)
    end_time = time.time()
    times.append(end_time - start_time)
    print(f"Time taken to sort {n} elements: {end_time - start_time:.6f} sec")

# Plot graph
plt.plot(sizes, times, marker='o')
plt.xlabel("Number of Elements (n)")
plt.ylabel("Time Taken (seconds)")
plt.title("Quick Sort Performance Analysis")
plt.grid(True)
plt.show()
