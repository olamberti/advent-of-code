trees = set()
for y, line in enumerate(open("d03.txt")):
    for x, char in enumerate(line.strip()):
        if char == "#": trees.add((x, y))
W, H = x, y

def check_rec(x, y):
    p1, p2 = 0, 0
    if (x, y) not in trees: return 0
    if x == W or y == H: return 0
    for Dx in range(1, W - x + 1):
        for Dy in range(0, H - y + 1):
            if Dx == 0 and Dy == 0: continue
            dx, dy = Dx, Dy
            nx, ny = x, y
            for _ in range(3):
                nx, ny = nx + dx, ny + dy
                dx, dy = -dy, dx
                if (nx, ny) not in trees: break
            else:
                if Dy == 0: p1 += 1
                p2 += 1
    return p2

print(sum(check_rec(x, y) for x, y in trees))