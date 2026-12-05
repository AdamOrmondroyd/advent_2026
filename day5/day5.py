# I think stick to string representation? and cast to int and back again?
# assume functions only involve single-digit numbers
from functools import partial
from itertools import permutations
from sys import argv, setrecursionlimit

setrecursionlimit(5000)

with open(argv[1], 'r') as f:
    l = f.readline().strip().split()

def _oct(x):
    return oct(int(x))[2:]

def replace(a, b, x):
    return x.replace(a, b)

def bksp(x):
    if len(x) == 1: return "0"
    return x[:-1]

functions = []

for li in l:
    li = li[1:-1]
    print(li)
    if li == 'oct':
        functions.append(_oct)
    elif li == 'bksp':
        continue  # skip as easier to do b without it
    elif '->' in li:
        functions.append(partial(replace, li[0], li[-1]))
    elif '*' in li:
        a = int(li[1])
        functions.append(partial(lambda a, x: str(int(x)*a), a))
    elif '/' in li:
        a = int(li[1])
        functions.append(partial(lambda a, x: str(int(x)//a), a))
    else:
        a = li[0]
        functions.append(partial(lambda a, x: x+a if x != "0" else a, a))

bunctions = functions.copy()
functions.append(bksp)

day5a = {0}
for fiii in functions:
    day5a |= {int(fiii("0"))}
    for fii in functions:
        day5a |= {int(f0(f1("0"))) for f0, f1 in permutations([fii, fiii])}
        for fi in functions:
            day5a |= {int(f0(f1(f2("0")))) for f0, f1, f2 in permutations([fi, fii, fiii])}
print(f"day 5a: {sum(day5a)}")

# time for recursion
# real limit is if result reaches 5 characters
# can always backspace, so also stop if backspace would create number already found

def pooh(x, day5b):
    if x in day5b or len(x) >= 5: return day5b
    day5b.add(x)
    # print(f"{day5b=}")
    for i in range(1, len(x)+1):
        for f in bunctions:
            day5b = pooh(f(x[:i]), day5b)
    return day5b

day5b = set()
pooh("0", day5b)
print(day5b)
print(f"day 5b: {sum(int(d) for d in day5b)}")
