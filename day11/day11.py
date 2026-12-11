import sys


def ok(line, acc):
    if len(line) != 5:
        if '<' == line[7]:
            if acc >= int(line[8]):
                return False
        else:
            if acc <= int(line[8]):
                return False
    return True

def line(line, acc):
    if not ok(line, acc):
        return acc
    if line[2] == 'acc':
        operand = int(line[4])
        if line[3] == '+':
            return acc + operand
        return acc - operand
    else:
        operand = int(line[2])
        if line[3] == '+':
            return acc + operand
        return operand - acc

def undo(line, acc):
    if line[2] == 'acc':
        operand = int(line[4])
        if line[3] == '+':
            return acc - operand
        return acc + operand
    else:
        operand = int(line[2])
        if line[3] == '+':
            return acc - operand
        return operand - acc


def undo_range(line, acc):
    u = sorted(undo(line, a) for a in acc)
    if len(line) == 5:
        return [u]
    ok0 = ok(line, u[0])
    ok1 = ok(line, u[1])
    cut = int(line[-1])
    if not ok0 and ok1:
        u = [cut+1, u[1]]
    elif ok0 and not ok1:
        u = [u[0], cut-1]
    elif not ok0 and not ok1:
        u = []
    ok0 = ok(line, acc[0])
    ok1 = ok(line, acc[1])
    if not ok0 and ok1:
        acc = [acc[0], cut]
    elif ok0 and not ok1:
        acc = [cut, acc[1]]
    elif ok0 and ok1:
        acc = []
    # print(f"{u=}")
    # print(f"{acc=}")
    # print(f"{overlap(u, acc)=}")
    return overlap(u, acc)

def overlap(r1, r2):
    if not r1:
        return [r2]
    if not r2:
        return [r1]
    # put them in ascending order
    if r1[0] > r2[0]:
        r1, r2 = r2, r1
    if r1[1] < r2[0]-1:
        return [r1, r2]
    return [[r1[0], r2[1]]]

def merge_ranges(r):
    # keep ranges in sorted order
    changed = True
    # print(f"{r=}")
    r = [ri for ri in r if r != []]
    while changed:
        changed = False
        rnew = [r[0]]
        # print(f"{rnew=}")
        r = r[1:]
        while r:
            m = overlap(rnew[-1], r[0])
            if len(m) == 2:
                rnew += m[1:]
            else:
                changed = True
                rnew = rnew[:-1] + m
            r = r[1:]
            # print(r)
        r = rnew
    # print("got out")
    return r



def day11b(line, ranges):
    # print(f"{ranges=}")
    hello = [i for j in [undo_range(line, r) for r in ranges] for i in j]
    hello = sorted(hello)
    # print(f"{hello=}")
    # need to remember to sort too fucking hell
    return merge_ranges(hello)


acc = int(sys.argv[2])
b = [[acc, acc]]
with open(sys.argv[1], 'r') as f:
    for l in f:
        l = l.strip().split()
        acc = line(l, acc)
        # print(l, acc)
with open(sys.argv[1], 'r') as f:
    for i, l in enumerate(reversed(f.readlines())):
        print(i)
        l = l.strip().split()
        b = day11b(l, b)
        print(f"{b=}")
print(f"day 11a: {acc}")
day11b = sum(bi[1] - bi[0] + 1 for bi in b)
print(f"day 11b: {day11b}")
