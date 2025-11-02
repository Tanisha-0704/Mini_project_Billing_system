import time
import random
import matplotlib.pyplot as plt

# Merge Sort Implementation
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):
    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


# Test Merge Sort performance
sizes = [100, 500, 1000, 2000, 5000, 10000]  # input sizes
times = []

print("Merge Sort Performance:\n")
for size in sizes:
    arr = random.sample(range(1, size * 10), size)  # random list of given size
    start = time.time()
    merge_sort(arr)  # run merge sort
    end = time.time()
    elapsed = end - start
    times.append(elapsed)
    print(f"Input size: {size}, Time taken: {elapsed:.6f} seconds")

# Plot graph
plt.plot(sizes, times, marker='o', color='b', linestyle='--')
plt.title("Merge Sort Performance")
plt.xlabel("Input Size (n)")
plt.ylabel("Time Taken (seconds)")
plt.grid(True)
plt.show()

