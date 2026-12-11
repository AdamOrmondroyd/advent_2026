import sys

import numpy as np


def ok(line, acc):
    if len(line) == 5:
        return True
    if '<' == line[7]:
        return acc < int(line[8])
    else:
        return acc > int(line[8])

def line(line, acc):
    if not ok(line, acc):
        return acc
    if line[2] == 'acc':
        operand = int(line[4])
        if line[3] == '+':
            return acc + operand
        return acc - operand
    else:
        operand = int(line[2])
        if line[3] == '+':
            return acc + operand
        return operand - acc

def undo(line, acc):
    if line[2] == 'acc':
        operand = int(line[4])
        if line[3] == '+':
            return acc - operand
        return acc + operand
    else:
        operand = int(line[2])
        if line[3] == '+':
            return acc - operand
        return operand - acc

def undo_range(line, lo, hi):
    ulo = undo(line, lo)
    uhi = undo(line, hi)
    ulo, uhi = np.minimum(ulo, uhi), np.maximum(ulo, uhi)
    if len(line) == 5:
        return ulo, uhi
    cut = int(line[-1])
    if line[7] == '<':
        uhi = np.minimum(uhi, cut-1)
        klo, khi = np.maximum(lo, cut), hi
    else:
        ulo = np.maximum(ulo, cut+1)
        klo, khi = lo, np.minimum(hi, cut)
    lo, hi = np.concatenate([ulo, klo]), np.concatenate([uhi, khi])
    keep = lo <= hi
    return lo[keep], hi[keep]

def merge_ranges(lo, hi):
    idx = np.argsort(lo)
    lo = lo[idx]
    hi = hi[idx]
    running_max_hi = np.maximum.accumulate(hi)
    keep = lo[1:] > running_max_hi[:-1] + 1
    return lo[np.concatenate([[True], keep])], running_max_hi[np.concatenate([keep, [True]])]

def day11b(line, lo, hi):
    return merge_ranges(*undo_range(line, lo, hi))


acc = int(sys.argv[2])
lo, hi = np.array([acc]), np.array([acc])
with open(sys.argv[1], 'r') as f:
    for l in f:
        l = l.strip().split()
        acc = line(l, acc)
print(f"day 11a: {acc}")

with open(sys.argv[1], 'r') as f:
    for  l in reversed(f.readlines()):
        l = l.strip().split()
        lo, hi = day11b(l, lo, hi)
day11b = (hi-lo+1).sum()
print(f"day 11b: {day11b}")
