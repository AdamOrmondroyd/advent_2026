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
    result = {}

    while front:
        result |= {f: moves for f in front}
        last_front, front = front, {
            n for p in front for s in d if (n := p + s) in grid and n not in last_front
        }
        moves += 1
    return result

def day10b(lines):
    grid = {
        x + y*1j: v for y, r in enumerate(lines.splitlines()) for x, v in enumerate(r) if v != '#'
    }
    front = tuple(p for p, v in grid.items() if v == '@')
    shelter = {p for p, v in grid.items() if v == 'S'}

    board = scoreboard(grid)

    counter = count()  # can't sort complex so need tiebreak

    def heap_element(moves, f):
        return moves + max(board[p] for p in f), next(counter), moves, f

    heap = [heap_element(0, front)]
    visited = set() # store every front seen

    while heap:
        _, _, moves, front = heappop(heap)
        if set(front) == shelter:
            return moves
        if front in visited:
            continue
        visited |= {front}
        moves += 1
        for f in {
            tuple(n if (n := p + di) in grid else p for p in front) for di in d
        } - visited:
            heappush(heap, heap_element(moves, f))

with open(sys.argv[1], 'r') as f:
    print(f"day 10b: {prod(day10b(l) for l in f.read().split("\n\n"))}")
