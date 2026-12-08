seed, S, L = [r.split()[-1] for r in open("d08.txt")]
S, L, N = int(S) - 1, int(L), 100000000000000

def f(n):
    if n < len(seed): return seed[n]
    i = -int(-(-1 + (1 + 8 * (n + 1 - len(seed)))**0.5) // 2)
    pos = n - len(seed) - (i * (i - 1)) // 2
    return f(2 * i - pos - 2)

for s in (S, S + N):
    print("".join([f(i) for i in range(s, s + L)]))