from collections import defaultdict

grid = defaultdict(list)
for r in open("d06.txt"):
    a, *bs = map(int, r.replace("-", ",").split(","))
    for b in bs:
        grid[a].append(b)
        grid[b].append(a)

def bfs(start):
    dist, queue = {start: 0}, [start]
    for a in queue:
        for b in grid[a]:
            if b not in dist:
                dist[b] = dist[a] + 1
                queue.append(b)
    return dist

# Reconstruct grid
corners = [a for a in grid if len(grid[a]) == 2]
dist_A = bfs(corners[0])
corner_B = min(corners[1:], key=dist_A.get)
dist_B, side = bfs(corner_B), dist_A[corner_B]

pos = {a: ((dist_A[a]-dist_B[a]+side)//2,
           (dist_A[a]+dist_B[a]-side)//2) for a in grid}

# P1
print(next(a for a, (x, y) in pos.items() if x == y == side//2))

# P2
coors = {1:(47,30), 2:(29,59), 3:(56,35)}
tx, ty = pos[2026]
diff = {a: (tx-pos[a][0], ty-pos[a][1]) for a in coors}

for i, j in ((0,1), (1,0)):
    for ox, oy in ((1,1), (1,-1), (-1,1), (-1,-1)):
        opts = {(x + ox*diff[a][i], y + oy*diff[a][j])
                for a, (x, y) in coors.items()}
        if len(opts) == 1: print(*opts.pop(), sep=",")