import numpy as np

# BOOLEAN INDEXING
arr[arr > 10]
np.where(arr > 10, 1, 0)
np.select(conditions, choices)
np.any(arr > 10)
np.all(arr > 10)
np.nonzero(arr)

# FANCY INDEXING
arr[[0, 2, 4]]
arr[:, [0, 2]]
arr[np.ix_([0, 2], [0, 2])]

# SORTING AND SEARCHING
np.sort(arr)
np.argsort(arr)
np.argmax(arr)
np.argmin(arr)
np.searchsorted(arr, 25)
np.partition(arr, 2)

# UNIQUE VALUES
np.unique(arr)
np.unique(arr, return_counts=True)
np.unique(arr, return_index=True)
np.unique(arr, return_inverse=True)

# RANDOM GENERATION
rng = np.random.default_rng(42)
rng.integers(1, 100, size=5)
rng.random(5)
rng.uniform(10, 50, size=5)
rng.normal(50, 10, size=100)
rng.choice(arr, size=3)
rng.shuffle(arr)
rng.permutation(arr)

# UFUNCS
np.add(a, b)
np.sqrt(arr)
np.exp(arr)
np.log(arr)
np.sum(arr)
np.mean(arr)
np.std(arr)