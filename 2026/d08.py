seed, S, L = [r.strip().split(': ')[1] for r in open("d08.txt")]
S, L, N = *map(int, [S, L]), 100000000000000

def f(n):
    if n < len(seed): return seed[n]
    i = -int(-(-1 + (1 + 8 * (n + 1 - len(seed)))**0.5) // 2)
    pos = n - len(seed) - (i * (i - 1)) // 2
    return f(2 *i - pos - 2)

for n in (0, N):
    print("".join([f(i) for i in range(n + S - 1, n + S - 1 + L)]))