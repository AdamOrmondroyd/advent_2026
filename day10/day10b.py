import sys
from heapq import heappop, heappush
from itertools import count
from math import prod

d = {1, -1, 1j, -1j}

def scoreboard(grid):
    # run 10a in reverse
    front = {p for p, v in grid.items() if v == 'S'}

    moves = 0
    last_front = set()
    result = {f: 0 for f in front}

    while front:
        last_front, front = front, {
            n for p in front for s in d if (n := p + s) in grid and n not in last_front
        }
        moves += 1
        result |= {f: moves for f in front}
    return result

def day10b(grid):
    counter = count()
    front = tuple(p for p, v in grid.items() if v == '@')
    shelter = {p for p, v in grid.items() if v == 'S'}

    board = scoreboard(grid)
    def score(f):
        return max(board[p] for p in f)

    def heap_element(moves, f):
        return moves + score(f), next(counter), moves, f

    moves = 0
    heap = [heap_element(moves, front)]
    visited = set() # store every front seen

    # the front has to be the whole set
    while True:
        _, _, moves, front = heappop(heap)
        if set(front) == shelter:
            break
        if front in visited:
            continue
        visited |= {front}
        front = {
                tuple(n if (n := p + di) in grid else p for p in front)
            for di in d
        } - visited
        moves += 1
        for f in front:
            heappush(heap, heap_element(moves, f))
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
