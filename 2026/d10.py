import heapq as hq

p1 = p2 = 1

for block in open("d10.txt").read().strip().split("\n\n"):
    rows = block.splitlines()
    W = max(map(len, rows)) + 1
    D = (1, -1, W, -W)
    grid = {x+y*W: c for y, row in enumerate(rows)
                     for x, c in enumerate(row) if c != "#"}
    rs = tuple(p for p in grid if grid[p] == "@")
    dist = {p: 0 for p in grid if grid[p] == "S"}

    # P1 - BFS
    q = list(dist)
    for p in q:
        for d in D:
            if (n := p+d) in grid and n not in dist:
                dist[n] = dist[p] + 1
                q.append(n)
    p1 *= sum(dist[r] for r in rs)

    # P2 - A*
    h = lambda rs: max(dist[r] for r in rs)
    front, seen = [(h(rs), 0, rs)], {rs: 0}

    while front:
        t, c, rs = hq.heappop(front)
        c = -c
        if c > seen[rs]: continue
        if t == c:
            p2 *= c
            break
        for d in D:
            nrs = tuple(p+d if p+d in grid else p for p in rs)
            if c+1 < seen.get(nrs, float("inf")):
                seen[nrs] = c+1
                hq.heappush(front, (c+1+h(nrs), -c-1, nrs))
print(p1)
print(p2)