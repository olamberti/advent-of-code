D = {1, -1, 1j, -1j}
T = {"#":set(), ".":D, "|":{1j,-1j}, "-":{1,-1},
     "F":{1,1j}, "7":{-1,1j}, "L":{1,-1j}, "J":{-1,-1j}}
C = [(T[e],n) for e, n in zip("|-F7LJ", [2, 3, 5, 7, 11, 13])]

grid = {x + y*1j: T[e] for y, r in enumerate(open("d09.txt"))
                       for x, e in enumerate(r.strip())}

for part in (1, 2):
    old = {}
    while old != grid:
        old = grid.copy()
        for p, ds in grid.items():
            if len(ds) <= 2: continue
            np = {d for d in ds if -d in grid.get(p+d, ())}
            nk = {d for d in np if len(grid[p+d]) == 2}

            if len(nk) == 2: np = nk
            elif part == 2 and len(nk) == 1 and len(np) > 2:
                f, b = p + next(iter(nk)), p
                while len(grid[f]) == 2:
                    f, b = f + next(iter(grid[f]-{b-f})), f
                np.discard(f - p)
            grid[p] = np
                    
    print(int(sum(cost * (1 + 1000*p.real + p.imag)
              for p, ds in grid.items()
              for dirs, cost in C if ds == dirs)))