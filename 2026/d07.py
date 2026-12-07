eqs = []
cx = lambda x: complex(*map(int, x.split(",")))

for r in open("d07.txt"):
    match r.split():
        case a, _, _, n:       eqs.append({a: 1, 1: cx(n)})
        case a, _, n, _, b:    eqs.append({a: 1, b: -1, 1: cx(n)})
        case a, _, _, b, _, c: eqs.append({a: 2, b: -1, c: -1, 1: 0})

pos = sorted({k for eq in eqs for k in eq if k != 1})
mat = [[eq.get(p, 0) for p in pos + [1]] for eq in eqs]

m, row, eps = len(mat), 0, 1e-10

for col in range(len(pos)):
    if row == m: break
    k = max(range(row, m), key=lambda k: abs(mat[k][col]))
    if abs(mat[k][col]) < eps: continue

    mat[row], mat[k] = mat[k], mat[row]
    mat[row] = [a / mat[row][col] for a in mat[row]]

    for j in range(m):
        if j != row and abs(f := mat[j][col]) > eps:
            mat[j] = [a - f*b for a, b in zip(mat[j], mat[row])]
    row += 1

for p in ("SHOVEL", "X"):
    z = next(r[-1] for r in mat if r[pos.index(p)] == 1)
    print(f"{round(z.real)},{round(z.imag)}")