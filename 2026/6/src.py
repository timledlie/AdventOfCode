from collections import defaultdict
import math

with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

graph = defaultdict(set)
for line in lines:
    a, bs = line.split('-')
    for b in bs.split(','):
        a, b = int(a), int(b)
        graph[a].add(b)
        graph[b].add(a)

dimension = int(math.sqrt(len(graph.keys())))
distance_corner_to_center = dimension - 1
corners = [light_id for light_id in graph.keys() if len(graph[light_id]) == 2]

candidate_centers = {}
for corner_id in corners:
    nodes_visited, frontier = {corner_id}, {corner_id}
    for step in range(distance_corner_to_center):
        frontier_next = set().union(*[graph[light_id] for light_id in frontier]) - nodes_visited
        nodes_visited.update(frontier_next)
        frontier = frontier_next
    candidate_centers[corner_id] = frontier

print(set.intersection(*candidate_centers.values()).pop())
