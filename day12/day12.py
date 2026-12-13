import sys
# remember it will cost one move to move from one room to another, in addition
# to moving through the room itself

d = {di: 1 for di in {1, -1, 1j, -1j}}

mundanes = {}
room = {}

def bfs(grid, start, exits):
    # dict of 
    front = {start: 0}
    result = {}
    last_front = set()
    while front:
        last_front, front = front, {
            n: front[p]+grid[p][s] for p in front for s in grid[p] if (n := p + s) in grid and n not in last_front
        }
        safe = front.keys() & exits
        exits -= safe
        result |= {s-start: front[s] for s in safe}
    return result

def get_sides(length):
    return {
        length//2*1j: {-1: 1},
        length//2: {-1j: 1},
        length-1 + length//2*1j: {1: 1},
        length//2 + (length-1)*1j: {1j: 1},
    }
    

with open(sys.argv[1], 'r') as f:
    for fi in f.read().split("\n\n\n"):
        fi = fi.split("\n\n")
        label = fi[0][-3]
        lines = fi[1].strip().splitlines()
        room[label] = {
            x + y*1j: v for y, r in enumerate(lines) for x, v in enumerate(r)
        }
        lines = fi[2].strip().splitlines()
        grid = {
            x + y*1j: d for y, r in enumerate(lines) for x, v in enumerate(r) if v != '#'
        }
        # we never need mundane really. really should check input that there is only a pair of entry/exits and the other two go nowhere
        # if start on left and get to right only, then top/bottom link impossible.
        # if start on left and get to top or bottom, check whether the other one links to the right.
        # remember each side only has one door.
        length = len(lines)
        sides = get_sides(length)
        # they're more connected than I first thought. Mentally sensible to bfs from
        # each side to any others, recording cost
        costs = {}
        for side, v in sides.items():
            costs[side] = bfs(grid, side, set(sides.keys()))
            costs[side] |= v
        # so everywhere you can get from a point is in costs[side].keys() (and the respective)
        mundanes[label] = costs

# mundane[depth][key]
mundanes = [mundanes]

def recursive(depth, mundane, room_layout):
    l = length**(depth+1)
    grid = {}
    for iy in range(length):
        for ix in range(length):
            iz = ix + iy*1j
            dz = iz * l / length
            mi = mundane[room_layout[iz]]
            grid |= {
                k + dz: v for k, v in mi.items()
            }
    costs = {}
    sides = get_sides(l)
    assert all(s in grid for s in sides)
    for side, v in sides.items():
        costs[side] = bfs(grid, side, set(sides.keys()))
        costs[side] |= v
    return costs

# do recursive expansions for all but the last one
maxdepth = int(sys.argv[2]) + 1
for depth in range(1, maxdepth):
    level = {label: recursive(depth, mundanes[-1], layout) for label, layout in room.items()}
    mundanes.append(level)
r = recursive(maxdepth, mundanes[-1], room['T'])
day12 = length**(maxdepth+1)
day12 = r[day12//2*1j][day12-1]
print(f"day 12: {day12}")
