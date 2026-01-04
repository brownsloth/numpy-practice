import numpy as np

"""
axis = 0 => downward/along one column/across rows like a tie around a horizontal bundle
axis = 1 => sideways/along a row/across columns like a tie around verticle bundle
axis tells NumPy which direction collapses
"""

a = np.array([[1, 2],[-1, -2]])
# mean of all elements
print(a.mean())
print(np.mean(a))
print(np.mean(a, axis=(0,1)))

# mean across the colum
print(a.mean(axis=0)) #expect [0,0]

# mean across rows
print(a.mean(axis=1)) #expect np.array([[1.5], [-1.5]])

