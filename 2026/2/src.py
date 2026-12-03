from collections import defaultdict
import itertools

with open("input.txt") as f:
    program = f.read().strip()

color_counts = defaultdict(int)
for instruction in program:
    color_counts[instruction] += 1

colors = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

all_distances = {}
for (x, y) in itertools.product(colors.keys(), repeat=2):
    xi, yi = colors[x], colors[y]
    if yi == xi:
        d = 6
    elif yi > xi:
        d = yi - xi
    else:
        d = 6 - (xi - yi)
    all_distances[(x, y)] = d

cur_color = 'r'
total_distance = 6 * color_counts[cur_color]
color_counts[cur_color] = 0
while True:
    if all(val == 0 for val in color_counts.values()):
        break
    max_distance, max_color = 0, None
    for next_color, count in color_counts.items():
        if count > 0:
            next_distance = all_distances[(cur_color, next_color)]
            if next_distance > max_distance:
                max_distance = next_distance
                max_color = next_color
    total_distance += max_distance + 6 * (color_counts[max_color] - 1)
    color_counts[max_color] = 0
    cur_color = max_color

print(total_distance)
