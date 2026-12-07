from sys import argv

import numpy as np

at = {}
_from = {}
between = {}

with open(argv[1], 'r') as f:
    for l in f:
        l = l.strip()
        k, v = l.split(' ', 1)
        if "at" in v:
            at[k] = np.array([int(x) for x in v.split()[-1].split(',')])
        elif "from" in v:
            _from[k] = [v.split()[-1], np.array([int(x) for x in v.split()[1].split(',')])]
        else:
            between[k] = [v.split()[-3], v.split()[-1]]

targets = ["SHOVEL"]

while targets:
    target = targets.pop(0)
    if target in at:
        continue
    if target in _from:
        f = _from[target]
        if f[0] in at:
            at[target] = at[f[0]] + f[1]
        else:
            targets.append(f[0])
    if target in between:
        b = between[target]
        if all(_b in at for _b in b):
            at[target] = (at[b[0]] + at[b[1]]) // 2
        else:
            targets += [_b for _b in b if _b not in at]
    targets.append(target)
print(at)
