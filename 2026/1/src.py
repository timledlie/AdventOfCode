from collections import defaultdict

with open("input.txt") as f:
    inventory = f.readlines()

counts = defaultdict(int)

for type_id in inventory:
    counts[int(type_id.strip())] += 1

counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
print(counts[0][0] * counts[1][0] * counts[2][0])