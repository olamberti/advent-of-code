trees = {x + y*1j for y, row in enumerate(open("d03.txt"))
                  for x, c in enumerate(row.strip()) if c == "#"}

p1, p2 = 0, 0
for t1 in trees:
    for t2 in trees:
        if t1 == t2: continue
        d = t2 - t1
        if d.real <= 0 or d.imag < 0: continue
        v = d * 1j
        if t1 + v not in trees or t2 + v not in trees: continue
        if d.imag == 0: p1 += 1
        p2 += 1

print(p1)
print(p2)