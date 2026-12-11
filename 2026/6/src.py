from collections import defaultdict
import math
import numpy as np

with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

graph = defaultdict(list)
for line in lines:
    a, bs = line.split('-')
    for b in bs.split(','):
        a, b = int(a), int(b)
        graph[a].append(b)
        graph[b].append(a)

dimension = int(math.sqrt(len(graph.keys())))

# assign coordinates to one edge
corners = [light_id for light_id in graph.keys() if len(graph[light_id]) == 2]
corner = corners[0] # grab an arbitrary corner
frontier = graph[corner][0] # grab an arbitrary neighbor to the corner
coords = np.zeros((dimension, dimension))
coords[0][0] = corner
coords[0][1] = frontier
nodes_visited = {corner, frontier}
for step in range(1, dimension - 1):
    for neighbor in graph[frontier]:
        if neighbor not in nodes_visited and len(graph[neighbor]) <= 3:
            coords[0][step + 1] = neighbor
            nodes_visited.add(neighbor)
            frontier = neighbor
            break

# walk from the edge across the rest of the square to assign rest of coordinates
for r in range(dimension - 1):
    for c in range(dimension):
        for neighbor in graph[coords[r][c]]:
            if neighbor not in nodes_visited:
                coords[r + 1][c] = neighbor
                nodes_visited.add(neighbor)
                break

fixed_coords = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}
target_id = 2026
# fixed_coords = {
#     1: (11, 20),
#     2: (10, 22),
#     3: (12, 20),
# }
# target_id = 7
for flips in range(1):
    for rotates in range(4):
        r1, c1 = np.argwhere(coords == 1)[0]
        r2, c2 = np.argwhere(coords == 2)[0]
        r3, c3 = np.argwhere(coords == 3)[0]
        if (r1 - fixed_coords[1][0]) == (r2 - fixed_coords[2][0]) == (r3 - fixed_coords[3][0]) and \
            (c1 - fixed_coords[1][1]) == (c2 - fixed_coords[2][1]) == (c3 - fixed_coords[3][1]):
            r, c = np.argwhere(coords == target_id)[0]
            print(r + (fixed_coords[1][0] - r1), c + (fixed_coords[1][1] - c1))
        coords = np.rot90(coords)
    coords = np.fliplr(coords)
