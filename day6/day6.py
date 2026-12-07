from math import inf
from sys import argv

import networkx as nx

g = nx.Graph()

with open(argv[1], 'r') as f:
    for l in f:
        u, l = l.strip().split('-')
        for v in l.split(','):
            g.add_edge(u, v)
all_pairs = dict(nx.all_pairs_shortest_path_length(g))

target = argv[2]

day6a = ''
mindist = inf
for k, v in all_pairs.items():
    dist = sum(v.values())
    if dist < mindist:
        mindist = dist
        day6a = k
print(f"{day6a=}")

if argv[1] == "example.txt":
    x1, y1 = 11, 20
    x2, y2 = 10, 22
    x3, y3 = 12, 20
else:
    x1, y1 = 47, 30
    x2, y2 = 29, 59
    x3, y3 = 56, 35

# check that things are axis aligned
assert nx.shortest_path_length(g, "1", "2") == abs(x1-x2) + abs(y1-y2)
assert nx.shortest_path_length(g, "2", "3") == abs(x2-x3) + abs(y2-y3)
assert nx.shortest_path_length(g, "3", "1") == abs(x3-x1) + abs(y3-y1)

# compute taxicab squares for 1 and 2, which leaves two points, and check distance to
# each from 3
# I guess iterate around 1 until it's the right distance from both 2 and 3?
# fastest would be to go round the smallest square, too lazy

def manhattan(x0, y0, x1, y1):
    return abs(x1-x0) + abs(y1-y0)

def day6b(x1, y1, l1, x2, y2, l2, x3, y3, l3, target):
    r1 = nx.shortest_path_length(g, l1, target)
    r2 = nx.shortest_path_length(g, l2, target)
    r3 = nx.shortest_path_length(g, l3, target)
    c1 = x1+r1, y1
    c2 = x1, y1+r1
    c3 = x1-r1, y1
    c4 = x1, y1-r1
    # i guess I can do each edge at once
    hits = 0
    xys = []
    for i in range(r1):
        for x, y in [(c1[0]-i, c1[1]+i), (c2[0]-i, c2[1]-i),
                     (c3[0]+i, c3[1]-i), (c4[0]+i, c4[1]+i)]:
            d2 = manhattan(x2, y2, x, y)
            d3 = manhattan(x3, y3, x, y)
            if d2 == r2 and d3 == r3:
                hits += 1
                xys.append((x, y))
    return xys, hits


xys, hits = day6b(x1, y1, "1", x2, y2, "2", x3, y3, "3", target)

# need a fourth uniquely-defined point to break the degeneracy
four = 3
hits4 = inf
while hits4 > 1:
    four += 1
    xy4, hits4 = day6b(x1, y1, "1", x2, y2, "2", x3, y3, "3", f"{four}")
four = f"{four}"
r4 = nx.shortest_path_length(g, four, target)
for x, y in xys:
    if manhattan(x, y, xy4[0][0], xy4[0][1]) == r4:
        print(f"day 6b: {x, y}")
        break
