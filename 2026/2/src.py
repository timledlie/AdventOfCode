with open("input.txt") as f:
    program = f.read().strip()

colors = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

cur = 0
distance = 0

for instruction in program:
    next_index = colors[instruction]
    if next_index == cur:
        distance += 6
    elif next_index > cur:
        distance += next_index - cur
    else:
        distance += 6 - (cur - next_index)
    cur = next_index

print(distance)
