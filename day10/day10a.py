import sys
from math import prod

d = {1, -1, 1j, -1j}

def day10a(grid):
    front = {p for p, v in grid.items() if v == '@'}
    shelter = {p for p, v in grid.items() if v == 'S'}

    moves = 0
    last_front = set()
    result = 0

    while shelter:
        last_front, front = front, {
            n for p in front for s in d if (n := p + s) in grid and n not in last_front
        }
        moves += 1
        safe = front & shelter
        shelter -= safe
        result += moves * len(safe)
    return result

values = []

with open(sys.argv[1], 'r') as f:
    for lines in f.read().split("\n\n"):
        grid = {
            x + y*1j: v for y, r in enumerate(lines.splitlines()) for x, v in enumerate(r) if v != '#'
        }
        values.append(day10a(grid))

print(f"{values=}")
print(f"day 10a: {prod(values)}")
