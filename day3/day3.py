import numpy as np
from scipy.signal import convolve2d

x = []
with open("day3.txt", 'r') as f:
    for line in f:
        row = []
        for l in line.strip():
            row.append(1 if l == "#" else 0)
        x.append(row)
x = np.array(x)

day3a = 0
for size in range(2, min(x.shape)+1):
    square = np.zeros((size, size))
    square[0, 0] = 1
    square[-1, 0] = 1
    square[0, -1] = 1
    square[-1, -1] = 1
    con = convolve2d(x, square)
    day3a += (con==4).sum()
print(f"day 3a: {day3a}")

def display(shape, x0, y0, x1, y1):
    x = np.zeros(shape, dtype=int)
    x2 = x1-(y1-y0)
    y2 = y1+(x1-x0)
    x3 = x0-(y1-y0)
    y3 = y0+(x1-x0)
    x[y0, x0] = 1
    x[y1, x1] = 1
    x[y2, x2] = 1
    x[y3, x3] = 1
    print(x.T)
    print()
    

day3b = 0
x = x.astype(bool)
for y0 in range(x.shape[0]):
    for x0 in range(x.shape[1]):
        if x[y0, x0]:
            for y1 in range(y0+1, x.shape[0]):
                for x1 in range(x0, x.shape[1]):
                    if x0 == x1 and y0 == y1: continue
                    x2 = x1-(y1-y0)
                    y2 = y1+(x1-x0)
                    x3 = x0-(y1-y0)
                    y3 = y0+(x1-x0)
                    if x2 < 0 or x3 < 0 or y1 >= x.shape[0] or y2 >= x.shape[1]:
                        continue
                    if x[y1, x1] and x[y2, x2] and x[y3, x3]:
                        day3b += 1
                        # display(x.shape, x0, y0, x1, y1)
print(f"day 3b: {day3b}")
