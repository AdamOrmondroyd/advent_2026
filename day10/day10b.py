import sys
from math import prod

d = {1, -1, 1j, -1j}

def day10b(grid):
    front = {tuple(p for p, v in grid.items() if v == '@')}
    shelter = {p for p, v in grid.items() if v == 'S'}

    moves = 0
    visited = set() # store every front seen

    # the front has to be the whole set
    while not any(set(f) == shelter for f in front):
        visited |= front
        front = {
            nf for f in front for di in d if (
                nf := tuple(
                    n if (n := p + di) in grid else p for p in f
                ) 
            ) not in visited
        }
        moves += 1
    return moves

values = []

with open(sys.argv[1], 'r') as f:
    for lines in f.read().split("\n\n"):
        print("hello")
        grid = {
            x + y*1j: v for y, r in enumerate(lines.splitlines()) for x, v in enumerate(r) if v != '#'
        }
        values.append(day10b(grid))

print(f"{values=}")
print(f"day 10b: {prod(values)}")
