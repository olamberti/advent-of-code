inf = float("inf")
acc, ds = 2026, {-inf: 1, inf: -1}

for line in open("d11.txt"):
    a, _, b, *k = line.split()[2:]
    s, n = (1, int(b)) if a == "acc" else (-1, int(a))
    gt = ">" in k
    c = int(k[-1]) + gt if k else inf

    # P1
    if (acc >= c) == gt: acc = n + s*acc

    # P2
    l, r = {}, {}
    for x, d in ds.items(): (l if x<c else r)[x] = d
    w = sum(l.values())
    l[c], r[c] = -w, r.get(c, 0) + w
    mov, stat = (r, l) if gt else (l, r)
    for x, d in mov.items():
        y = n + s*x + (s<0)
        stat[y] = stat.get(y, 0) + s*d
    ds = {x:d for x,d in stat.items() if d}

print(acc)
print(sum(d for x,d in ds.items() if x <= 2026))