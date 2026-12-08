from time import sleep
import sys

# do i zero index for my sanity? Try stick to 1

with open(sys.argv[1], 'r') as f:
    lines = [l.strip() for l in f]
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1])
    length = int(lines[2].split()[-1])

def s(n):
    return n*(n+1)//2

largest_index_required = start + length - 1
largest_n_required = 1
while len(seed) + s(largest_n_required) < largest_index_required:
    largest_n_required += 1

sn = [s(i) for i in range(largest_n_required+2)]  # S[0] = 0, and one more for a treat
print(f"{sn=}")

def find_step(index):
    if index <= len(seed):
        return 0
    index = index - len(seed)
    for i in range(largest_n_required + 1):
        if sn[i] < index <= sn[i+1]:
            return i+1

def parent(child):
    print(f"{child=}")
    if child <= len(seed):
        return child
    step = find_step(child)
    print(f"{step=}")
    big_left = sn[step-1]+len(seed)
    big_right = big_left + step
    small_left = step
    # sleep(4)
    return parent((big_left+big_right-child)-big_left+small_left)

password = ""
for i in range(start, start+length):
    print(f"{(idx:=parent(i))=}")
    password += seed[idx-1]
print(f"{password=}")
