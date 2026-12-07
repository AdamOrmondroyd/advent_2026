from sys import argv

import numpy as np
from scipy.linalg import lstsq, solve

# set up system of linear equations
# at are 1*x = at
# oh there are two dimensions to do
# ah scipy.linalg.solve supports a @ x = b
# with a = (N, N) and b = (N, NRHS)
# I think I need to go through and find how many unique symbols there are
labels = set()
ignore = {"is", "at", "from", "between"}
with open(argv[1], 'r') as f:
    lenf = 0
    for l in f:
        lenf += 1
        l = {li for li in l.strip().split() if ',' not in li}
        labels |= l
    labels = np.array(list(labels-ignore))
    b = np.zeros((lenf, 2))
    a = np.zeros((lenf, len(labels)))

with open(argv[1], 'r') as f:
    for i, l in enumerate(f):
        l = l.strip()
        k, v = l.split(' ', 1)
        if "at" in v:
            a[i, labels==k] = 1
            b[i] = np.array([int(x) for x in v.split()[-1].split(',')])
        elif "from" in v:
            v1 = v.split()[-1]
            a[i, labels==k] = 1
            a[i, labels==v1] = -1
            b[i] = np.array([int(x) for x in v.split()[1].split(',')])
        else:
            x = v.split()[-3]
            y = v.split()[-1]
            a[i, labels==k] = 1
            a[i, labels==x] = -0.5
            a[i, labels==y] = -0.5

print(f"{len(labels)=}")
print(f"{a.shape=}")
print(f"{b.shape=}")
x = lstsq(a, b)[0]
print(x.shape)
print(labels=="SHOVEL")
print(f"{x[labels=="SHOVEL"]=}")
print(f"{x[labels=="X"]=}")
