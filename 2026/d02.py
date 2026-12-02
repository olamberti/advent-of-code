pattern, program = "roygbv", open("d02.txt").read().strip()

def dist(a, b):
    return 6 - (pattern.index(a) - pattern.index(b)) % 6

print(sum(dist(a, b) for a, b in zip("r" + program, program)))
print(6 * len(program) - max((-pattern.index(c)) % 6 for c in set(program)))