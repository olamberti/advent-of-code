seed, S, L = [r.split()[-1] for r in open("d08.txt")]
S, L, N = int(S) - 1, int(L), 100000000000000

def f(n):
    if (t := n - len(seed)) < 0: return seed[n]
    i = -int(-((8*t + 9)**0.5 - 1) // 2)
    pos = t - (i * (i - 1)) // 2
    return f(2 * i - pos - 2)

for s in (S, S + N):
    print("".join([f(i) for i in range(s, s + L)]))