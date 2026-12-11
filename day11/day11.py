import sys


def line(line, acc):
    if len(line) != 5:
        if '<' == line[7]:
            if acc >= int(line[8]):
                return acc
        else:
            if acc <= int(line[8]):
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
    print(f"{operand=}")


acc = int(sys.argv[2])
with open(sys.argv[1], 'r') as f:
    for l in f:
        l = l.strip().split()
        acc = line(l, acc)
        print(l, acc)
print(f"day 11a: {acc}")
