from collections import defaultdict

grid = defaultdict(list)
for r in open("d06.txt"):
    a, *bs = map(int, r.replace("-", ",").split(","))
    for b in bs: grid[a].append(b); grid[b].append(a)

def bfs(start):
    dist, q = {start: 0}, [start]
    for a in q:
        for b in grid[a]:
            if b not in dist:
                dist[b] = dist[a] + 1
                q.append(b)
    return dist

cs = [a for a in grid if len(grid[a]) == 2]
d_A = bfs(cs[0])
c_B = min(cs[1:], key=d_A.get)
d_B, side = bfs(c_B), d_A[c_B]

# P1
print(next(a for a in grid if d_A[a] == d_B[a] == side))

# P2
ref = {1:(47,30), 2:(29,59), 3:(56,35)}
pos = {a: ((d_A[a]-d_B[a]+side)//2,
           (d_A[a]+d_B[a]-side)//2) for a in (*ref, 2026)}
x, y = pos[2026]
(x1, y1), (x2, y2), (x3, y3) = ((pos[k][0]-x, pos[k][1]-y)
                                  for k in ref)
c1, c2, c3 = x2*y3-x3*y2, x3*y1-x1*y3, x1*y2-x2*y1
print(*((c1*a + c2*b + c3*c)//(c1+c2+c3)
        for a, b, c in zip(*ref.values())), sep=",")