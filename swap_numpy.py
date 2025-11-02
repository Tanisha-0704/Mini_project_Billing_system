import numpy as np

# Step 1: Create a 2D array
array = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])

print("Original Array:")
print(array)

# Step 2: Swap column 0 and column 2
array[:, [0, 2]] = array[:, [2, 0]]

print("\nArray after swapping column 0 and column 2:")
print(array)
