am, cx = [], lambda x: complex(*map(int, x.split(",")))

for r in open("d07.txt"):
    match r.split():
        case p,_,_,n: am.append({p: 1, 1: cx(n)})
        case p1,_,n,_,p2: am.append({p1: 1, p2: -1, 1: cx(n)})
        case p1,_,_,p2,_,p3: am.append({p1: 2, p2: -1, p3: -1, 1: 0})

# Gauss-Jordan elimination
for r1 in am:
    p = next(v for v in r1 if r1[v] and v != 1)
    n = r1[p]
    for v in r1: r1[v] /= n
    for r2 in am:
        if r2 is not r1 and (f := r2.get(p)):
            for v in r1: r2[v] = r2.get(v, 0) - f*r1[v]

for p in ("SHOVEL", "X"):
    z = next(r[1] for r in am if r.get(p))
    print(f"{round(z.real)},{round(z.imag)}")