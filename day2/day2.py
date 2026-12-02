with open("day2.txt", "r") as f:
    x = f.readline().strip()
order = "roygbv"

y = {}
for i, o in enumerate(order):
    y[o] = i

def difference(loc, dest):
    return (y[dest] - y[loc] - 1) % len(order) + 1

def day2a(program, start='r'):
    loc = start
    total = 0
    for dest in program:
        total += difference(loc, dest)
        loc = dest
    return total

print(f"day 2a: {day2a(x)}")

count = {o: sum(o == xi for xi in x) for o in order}
new_order = "rvbgyo"
new_program = ""
for o in new_order:
    new_program += o * count[o]

print(f"day 2b: {day2a(new_program)}")
