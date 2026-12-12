acc, inf = 2026, float("inf")
ds = {-inf: 1, inf: -1}

for line in open("d11.txt"):
    a, _, b, *k = line.split()[2:]
    s, n = (1, int(b)) if a == "acc" else (-1, int(a))
    gt = ">" in k
    c = int(k[-1]) + gt if k else inf

    # P1
    if (acc >= c) == gt: acc = n + s*acc

    # P2
    mo, st = {}, {}
    for x, d in ds.items(): (mo if (x>=c)==gt else st)[x] = d
    w = sum(mo.values())
    mo[c], st[c] = mo.get(c, 0) - w, st.get(c, 0) + w
    for x, d in mo.items():
        y = n + s*x + (s<0)
        st[y] = st.get(y, 0) + s*d
    ds = {x:d for x,d in st.items() if d}

print(acc)
print(sum(d for x,d in ds.items() if x <= 2026))