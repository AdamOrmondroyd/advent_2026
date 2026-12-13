import sys
# remember it will cost one move to move from one room to another, in addition
# to moving through the room itself

d = {1, -1, 1j, -1j}

mundane = {}
room = {}

def bfs(grid, front, exits):
    # dict of 
    moves = 0
    result = {}
    last_front = set()
    while front:
        last_front, front = front, {
            n for p in front for s in d if (n := p + s) in grid and n not in last_front
        }
        moves += 1
        safe = front & exits
        exits -= safe
        result |= {s: moves for s in safe}
    return result


with open(sys.argv[1], 'r') as f:
    for fi in f.read().split("\n\n\n"):
        fi = fi.split("\n\n")
        label = fi[0][-3]
        lines = fi[1].strip().splitlines()
        room[label] = {
            x + y*1j: v for y, r in enumerate(lines) for x, v in enumerate(r)
        }
        lines = fi[2].strip().splitlines()
        print(f"{lines=}")
        grid = {
            x + y*1j for y, r in enumerate(lines) for x, v in enumerate(r) if v != '#'
        }
        # we never need mundane really. really should check input that there is only a pair of entry/exits and the other two go nowhere
        # if start on left and get to right only, then top/bottom link impossible.
        # if start on left and get to top or bottom, check whether the other one links to the right.
        # remember each side only has one door.
        length = len(lines)
        sides = {
            length//2*1j: {length//2*1j-1: 1},
            length//2: {length//2-1j: 1},
            length-1 + length//2*1j: {length-1 + length//2*1j+1: 1},
            length//2 + (length-1)*1j: {length//2 + (length-1)*1j+1j: 1},
        }
        # they're more connected than I first thought. Mentally sensible to bfs from
        # each side to any others, recording cost
        costs = {}
        for side in sides:
            front = {side}
            print(f"{front=}")
            costs[side] = bfs(grid, front.copy(), set(sides.keys()))
        print(costs)
        costs |= sides
        # so everywhere you can get from a point is in costs[side].keys() (and the respective)
        print(f"{set().union(*c.values() for c in costs.values())=}")
        if not set().union(*c.values() for c in costs.values()):
            print(f"{label} is empty!")
