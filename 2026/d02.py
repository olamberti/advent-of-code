program = open("d02.txt").read().strip()
pattern = "roygbv"
dist = {c: pattern.index(c) for c in pattern}
moves = {}
for s in pattern:
    moves[s] = {}
    for t in pattern:
        if s == t: moves[s][t] = 6
        elif dist[t] > dist[s]: moves[s][t] = dist[t] - dist[s]
        else: moves[s][t] = 6 - dist[s] + dist[t]

def run(p):
    ans, pos = 0, "r"
    for c in p:
        ans += moves[pos][c]
        pos = c
    return ans

print(run(program))

p2, pos = 0, "r"
counts = {c: program.count(c) for c in pattern}
while sum(counts.values()) > 0:
    if counts[pos] > 0:
        p2 += 6 * counts[pos]
        counts[pos] = 0
    else:
        next_pos = max((c for c in pattern if counts[c] > 0), key=lambda c: moves[pos][c])
        p2 += moves[pos][next_pos]
        counts[next_pos] -= 1
        pos = next_pos
        
print(p2)

