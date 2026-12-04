def equal(a, b):
    return a == b or a == '?' or b == '?'

def all_equal(a, b):
    return all(equal(ai, bi) for ai, bi in zip(a, b))

def unique(a):
    return ''.join(set(a)-set('?'))

def length(line):
    for i in range(max(1, len(unique(line))), len(line)):
        if all_equal(line, line[i:]):
            # test the stride
            for ii in range(i, len(line), i):
                if not(all_equal(line, line[ii:])):
                    break
            else:
                return i
    return len(line)

with open("day4.txt", 'r') as f:
    day4a = 0
    big = ''
    for line in f:
        line = line.strip()
        big += line
        day4a += length(line)
    print(f"day 4a: {day4a}")

day4b = length(big)
print(f"day 4b: {day4b}")
