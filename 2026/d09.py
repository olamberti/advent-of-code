
D = {1, -1, 1j, -1j}
T = {"#": {}, ".": D,
         "|": {1j, -1j}, "-": {1, -1},
         "F": {1, 1j}, "7": {-1, 1j},
         "L": {1, -1j}, "J": {-1, -1j}}
C = [(T[c], n) for c, n in zip("|-F7LJ", [2, 3, 5, 7, 11, 13])]

grid = {x + y*1j: T[c] for y, r in enumerate(open("d09.txt"))
                       for x, c in enumerate(r.strip())}
while True:
    new = False
    for p, ds in grid.items():
        if len(ds) <= 2: continue
        np = {d for d in ds if -d in grid.get(p+d, {})}
        nk = {d for d in np if len(grid[p+d]) == 2}
        if len(nk) == 2: np = nk
        if np != ds: grid[p] = np; new = True
    if not new: break

print(int(sum(cost * (1 + 1000*pos.real + pos.imag)
              for pos, dirs in grid.items()
              for ds, cost in C if ds == dirs)))

# p2 tbd