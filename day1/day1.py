import numpy as np

x = np.loadtxt("day1.txt").astype(int)
u = np.unique(x)
i = np.argsort((x[:, None] == u).sum(axis=0))
y = np.prod(u[i[-3:]])
print(f"day 1a: {y}")
y = np.prod(u[i[:3]])
print(f"day 1b: {y}")
