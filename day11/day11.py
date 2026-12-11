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


def day11b(line, acc):
    u = undo(line, acc)
    if len(line) == 5:
        return {u}
    x = set()
    if ok(line, u):
        x.add(u)
    if not ok(line, acc):
        x.add(acc)
    return x



acc = int(sys.argv[2])
b = {acc}
with open(sys.argv[1], 'r') as f:
    for l in f:
        l = l.strip().split()
        acc = line(l, acc)
        print(l, acc)
with open(sys.argv[1], 'r') as f:
    for i, l in enumerate(reversed(f.readlines())):
        print(i)
        l = l.strip().split()
        bnew = set()
        for bi in b:
            bnew |= day11b(l, bi)
        b = bnew
        print(f"{min(b)=}")
        print(f"{max(b)=}")
        print(f"{len(b)=}")
print(f"day 11a: {acc}")
print(f"day 11b: {len(b)}")
