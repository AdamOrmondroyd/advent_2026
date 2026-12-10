import sys
from collections import Counter
from math import prod

d = {1, -1, 1j, -1j}

with open(sys.argv[1], 'r') as f:
    lines = f.read().splitlines()
blanks = [i for i, l in enumerate(lines) if l == ""]
grid = {
    x + y*1j: v for y, r in enumerate(lines) for x, v in enumerate(r) if v != '#'
}
front = {p for p, v in grid.items() if v == '@'}
shelter = {p for p, v in grid.items() if v == 'S'}

moves = 0
last_front = set()
day10a = Counter()

while shelter:
    last_front, front = front, {
        n for p in front for s in d if (n := p + s) in grid and n not in last_front
    }
    moves += 1
    safe = front & shelter
    shelter -= safe
    for p in safe:
        k = sum(b < p.imag for b in blanks)
        day10a[k] += moves
print(f"day 10a: {prod(day10a.values())}")
