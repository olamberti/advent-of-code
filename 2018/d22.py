import re

depth, tx, ty = map(int, re.findall(r'\d+', open('d22.txt').read()))
geo = [[0] * (ty + 1) for _ in range(tx + 1)]
ero = [[0] * (ty + 1) for _ in range(tx + 1)]

for y in range(ty + 1):
    for x in range(tx + 1):
        if (x, y) == (0, 0) or (x, y) == (tx, ty):
            geo[x][y] = 0
        elif y == 0:
            geo[x][y] = x * 16807
        elif x == 0:
            geo[x][y] = y * 48271
        else:
            geo[x][y] = ero[x-1][y] * ero[x][y-1]
        ero[x][y] = (geo[x][y] + depth) % 20183

print(sum(ero[x][y] % 3 for x in range(tx + 1) for y in range(ty + 1)))

# part 2 TBD