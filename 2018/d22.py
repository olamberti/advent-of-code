import re
from functools import cache
import heapq as hq

depth, tx, ty = map(int, re.findall(r'\d+', open('d22.txt').read()))
W, H  = tx + 50, ty + 100

@cache
def ero(x, y):
    if (x, y) in ((0, 0), (tx, ty)): geo = 0
    elif y == 0: geo = x * 16807
    elif x == 0: geo = y * 48271
    else: geo = ero(x-1, y) * ero(x, y-1)
    return (geo + depth) % 20183

@cache
def t(x, y):
    return ero(x, y) % 3

print(sum(t(x, y) for x in range(tx + 1) for y in range(ty + 1)))

start, goal = (0, 0, 1), (tx, ty, 1)
dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]

def heuristic(x, y, tool):
    return abs(tx-x) + abs(ty-y) + 7*(tool != 1)

dist, frontier = {start: 0}, [(heuristic(*start), 0, start)]
while frontier:
    _, cost, state = hq.heappop(frontier)
    if cost > dist[state]: continue
    if state == goal:
        print(cost)
        break
    x, y, tool = state
    moves = [(7, (x, y, 3-tool-t(x, y)))]
    for dx, dy in dirs:
        nx, ny = x + dx, y + dy
        if 0 <= nx and 0 <= ny and tool != t(nx, ny):
            moves.append((1, (nx, ny, tool)))
    for dt, s in moves:
        nc = cost + dt
        if nc < dist.get(s, float("inf")):
            dist[s] = nc
            hq.heappush(frontier, (nc + heuristic(*s), nc, s))