from collections import defaultdict

grid = defaultdict(list)
for r in open("d06.txt"):
    a, *bs = map(int, r.replace("-", ",").split(","))
    for b in bs: grid[a].append(b); grid[b].append(a)

def bfs(start):
    dist, q = {start: 0}, [start]
    for a in q:
        for b in grid[a]:
            if b not in dist: dist[b] = dist[a] + 1; q.append(b)
    return dist

S = int(len(grid)**0.5) - 1
c1 = bfs(next(a for a in grid if len(grid[a]) == 2))
c2 = bfs(next(a for a in grid if len(grid[a]) == 2 and c1[a] == S))

# P1
print(next(a for a in grid if c1[a] == c2[a] == S))

# P2
cross = lambda a, b: a.real*b.imag - a.imag*b.real

ref = [47+30j, 29+59j, 56+35j]
a, b, c, t = (complex(c1[i], c2[i]) for i in (1, 2, 3, 2026))
w1, w2, w3 = cross(b-t, c-t), cross(c-t, a-t), cross(a-t, b-t)
p = sum(w * r for w, r in zip((w1, w2, w3), ref)) / (w1 + w2 + w3)
print(round(p.real), round(p.imag), sep=",")