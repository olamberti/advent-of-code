p1 = 1
for block in open("d10.txt").read().strip().split("\n\n"):
    grid = {x + y*1j: c for y, row in enumerate(block.splitlines())
                        for x, c in enumerate(row) if c != "#"}

    rs = {p for p in grid if grid[p] == "@"}
    ss = {p for p in grid if grid[p] == "S"}

    s = 0
    for r in rs:
        front, seen, steps = {r}, {r}, 0
        while not front & ss:
            front = {p+d for p in front for d in (1, -1, 1j, -1j)} & grid.keys() - seen
            seen |= front
            steps += 1
        s += steps
    p1 *= s

print(p1)

#p2 tbd