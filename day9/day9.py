import sys

# pad with #
with open(sys.argv[1], 'r') as f:
    lines = [['#', *l.strip(), '#'] for l in f]
lines = [['#'] * len(lines[0])] + lines + [['#'] * len(lines[0])]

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

print(f"day 8a: {cost(lines)}")
