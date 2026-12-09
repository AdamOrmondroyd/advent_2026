import sys
from copy import deepcopy

# pad with #
with open(sys.argv[1], 'r') as f:
    lines = [['#', *l.strip(), '#'] for l in f]
lines = [['#'] * len(lines[0])] + lines + [['#'] * len(lines[0])]

def pcb(lines):
    lines = [line[1:-1] for line in lines[1:-1]]
    for line in lines:
        print(''.join(line))

tiles = {'#', '|', '-', 'F', 'L', 'J', '7'}  # leave out damaged .
con_above = {'|', 'F', '7'}
con_left = {'-', 'F', 'L'}
con_right = {'-', '7', 'J'}
con_below = {'|', 'L', 'J'}
not_above = tiles - con_above
not_left = tiles - con_left
not_right = tiles - con_right
not_below = tiles - con_below
dot = {'.'}
blocked = {'#'}

times = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '#': 0,
    '.': 0,
}

def determine(x, y, lines):
    possible = tiles.copy()
    possible -= blocked
    if lines[y-1][x] in con_above:
        possible &= con_below
    if lines[y+1][x] in con_below:
        possible &= con_above
    if lines[y][x+1] in con_right:
        possible &= con_left
    if lines[y][x-1] in con_left:
        possible &= con_right
    if lines[y-1][x] not in con_above | dot:
        possible -= con_below
    if lines[y+1][x] not in con_below | dot:
        possible -= con_above
    if lines[y][x+1] not in con_right | dot:
        possible -= con_left
    if lines[y][x-1] not in con_left | dot:
        possible -= con_right
    return possible

def cost(lines):
    c = 0
    for y in range(1, len(lines)-1):
        for x in range(1, len(lines[0])-1):
            c += times[lines[y][x]] * (y + 1000*(x-1))
    return c

changed = 1
while changed:
    changed = 0
    for y in range(1, len(lines)-1):
        for x in range(1, len(lines[0])-1):
            if lines[y][x] == '.':
                tile = determine(x, y, lines)
                if len(tile) == 1:
                    changed += 1
                    lines[y][x] = tile.pop()

print(f"day 9a: {cost(lines)}")

def convert(dx, dy, tile):
    if tile in {'F', 'J'}:
        dx, dy = -dy, -dx
    elif tile in {'L', '7'}:
        dx, dy = dy, dx
    return dx, dy

def closed_loops(x, y, x1, y1, lines):
    # candidate move to x1, y1. check that if we follow the route we don't end up with
    # the next . next to x
    dx = x1 - x
    dy = y1 - y
    while lines[y1][x1] != '.':
        dx, dy = convert(dx, dy, lines[y1][x1])
        x1 = x1 + dx
        y1 = y1 + dy
    return x1, y1

def day9b(x, y, lines):
    candidates = determine(x, y, lines)
    # if x, y has one determined neighbour, and a closed loop from that neighbour ends
    # at another neighbour, the candidate can be discarded
    count = 0
    if lines[y-1][x] in con_above:
        count += 1
    if lines[y+1][x] in con_below:
        count += 1
    if lines[y][x+1] in con_right:
        count += 1
    if lines[y][x-1] in con_left:
        count += 1
    pointing = [(dx, dy) for dx, dy, con in [
        (0, -1, con_above), (0, 1, con_below),
        (1, 0, con_right), (-1, 0, con_left),
    ] if lines[y+dy][x+dx] in con]
    if len(pointing) != 1:
        return candidates
    dx, dy = pointing[0]
    x1, y1 = closed_loops(x, y, x+dx, y+dy, lines)
    dx1, dy1 = x1-x, y1-y
    if abs(dx1) + abs(dy1) == 1:
        opens = {(0, -1): con_below, (0, 1): con_above,
                 (1, 0): con_left, (-1, 0): con_right}
        candidates -= opens[(dx1, dy1)]
    return candidates

changed = 1
while changed:
    changed = 0
    for y in range(1, len(lines)-1):
        for x in range(1, len(lines[0])-1):
            if lines[y][x] == '.':
                tile = day9b(x, y, lines)
                if len(tile) == 1:
                    changed += 1
                    lines[y][x] = tile.pop()

print(f"day 9b: {cost(lines)}")
