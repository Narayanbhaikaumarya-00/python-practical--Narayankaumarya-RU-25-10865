# Name: Piyush Kumar | Roll No: RU-25-10964 | Unit: 4 | Question: 4.3
import numpy as np

np.random.seed(42)
data = np.random.randint(50, 200, size=120).astype(float)
matrix = data.reshape(30, 4)
weekly = matrix.reshape(3, 10, 4)

# Inject one invalid value and replace with median
matrix[5, 2] = -1
valid_median = np.median(matrix[matrix >= 0])
matrix[matrix < 0] = valid_median

print("Shape (30,4):", matrix.shape, "| Weekly (3,10,4):", weekly.shape)
print("Store Totals (col sum):", matrix.sum(axis=0))
print("Store Means (col mean):", np.round(matrix.mean(axis=0), 2))
print("Store Std (col std):", np.round(matrix.std(axis=0), 2))
print("Best Day Index per Store:", matrix.argmax(axis=0))
print("Week 1, Store 1 slice:", weekly[0, :, 0])

p90 = np.percentile(matrix, 90)
outliers = matrix[matrix > p90]
print(f"Outliers (> {p90:.1f}):", outliers)

share = (matrix / matrix.sum(axis=1, keepdims=True)) * 100
print("Day 1 Percentage Share per Store:", np.round(share[0], 2))
