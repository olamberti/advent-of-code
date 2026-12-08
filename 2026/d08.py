seed, S, L = [r.strip().split(': ')[1] for r in open("d08.txt")]
S, L = map(int, [S, L])

p, i = seed, 0
while len(p) < S + L:
    p += p[i:i+i+1][::-1]
    i += 1

print(p[S-1:S-1+L])
#p2 tbd