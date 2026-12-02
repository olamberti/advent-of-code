program = open("d02.txt").read().strip()
pattern = "roygbv"

def dist(a, b):
    return 6 - (pattern.index(a) - pattern.index(b)) % 6

def run(p):
    ans, pos = 0, "r"
    for c in p:
        ans += dist(pos, c)
        pos = c
    return ans

print(run(program))

p2, pos, counts = 0, "r", {c: program.count(c) for c in pattern}
while any(counts.values()):
    if counts[pos] > 0:
        p2 += 6 * counts[pos]
        counts[pos] = 0
    else:
        next_pos = max((c for c in pattern if counts[c] > 0), key=lambda c: dist(pos, c))
        p2 += dist(pos, next_pos)
        counts[next_pos] -= 1
        pos = next_pos

print(p2)