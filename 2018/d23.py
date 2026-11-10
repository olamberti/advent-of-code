import re

nanobots = []
for line in open("d23t.txt"):
    ns = list(map(int, re.findall(r'-?\d+', line)))
    pos = tuple(ns[:3])
    r = ns[3]
    nanobots.append((r, pos))

# Part 1
nanobots.sort(reverse=True)
pos, r, p1 = nanobots[0][1], nanobots[0][0], 0

for r2, pos2 in nanobots:
    if abs(pos[0] - pos2[0]) + abs(pos[1] - pos2[1]) + abs(pos[2] - pos2[2]) <= r:
        p1 += 1
print(p1)

# Part 2
# Needs to be solved...