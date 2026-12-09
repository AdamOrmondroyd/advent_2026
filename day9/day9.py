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

# DFS where done when path length is size - number of #
# we can reuse determine to see what options available
required_length = sum(sum(0 if li == '#' else 1 for li in line) for line in lines)
print(required_length)

# maybe just forget trying to fill the map in as i go, and just dfs?
    
def convert(dx, dy, tile):
    if tile in {'F', 'J'}:
        dx, dy = -dy, -dx
    elif tile in {'L', '7'}:
        dx, dy = dy, dx
    return dx, dy

# need to start from known tile
# visited = [(1, 1)]
# options = {(1, 1): {'F'}}
# x = 2
# y = 1
visited = [(2, 1)]
options = {(2, 1): {'F'}}
x = 3
y = 1
# if i have any options, i take one
# if no options, go back
day9b = deepcopy(lines)
pcb(lines)

while len(visited) < required_length:
    print(len(visited) / required_length)
    print(x, y)
    # print()
    # pcb(day9b)
    # print(x, y, lines[y][x])
    # print(f"{len(visited)=}")
    # print(visited)
    if (x, y) not in visited:
        if day9b[y][x] == '.':
            # print("determine")
            option = determine(x, y, day9b)
        else:  # have to do what map says
            option = {day9b[y][x]}
        # print(f"{option=}")
        if '#' in option: exit()
        # remove already-visited choices
        visited.append((x, y))
        options[x, y] = option

    # print(visited)
    dx = x - visited[-2][0]
    dy = y - visited[-2][1]
    # print(f"{(dx, dy)=}")
    option = options[(x, y)]
    if option:
        choice = option.pop()
        day9b[y][x] = choice
        # print(f"{choice=}")
        dx, dy = convert(dx, dy, choice)
        # print(f"{(dx, dy)=}")
        assert abs(dx)+abs(dy) == 1
        if (x+dx, y+dy) not in visited:
            x += dx
            y += dy
        # check 
    else:
        options.pop((x, y))
        visited = visited[:-1]
        day9b[y][x] = lines[y][x]
        x, y = visited[-1]

print(f"day 9b: {cost(day9b)}")
