eqs, cx = [], lambda x: complex(*map(int, x.split(",")))

for r in open("d07.txt"):
    match r.split():
        case p,_,_,n: eqs.append({p: 1, 1: cx(n)})
        case p1,_,n,_,p2: eqs.append({p1: 1, p2: -1, 1: cx(n)})
        case p1,_,_,p2,_,p3: eqs.append({p1: 2, p2: -1, p3: -1, 1: 0})

# Gauss-Jordan elimination
for e1 in eqs:
    piv = next(v for v in e1 if e1[v] and v != 1)
    n = e1[piv]
    for v in e1: e1[v] /= n
    for e2 in eqs:
        if e2 is not e1 and (f := e2.get(piv)):
            for v in e1: e2[v] = e2.get(v, 0) - f*e1[v]

for p in ("SHOVEL", "X"):
    z = next(eq[1] for eq in eqs if eq.get(p))
    print(f"{round(z.real)},{round(z.imag)}")