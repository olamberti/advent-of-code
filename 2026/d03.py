trees = {x + y*1j for y, row in enumerate(open("d03.txt"))
                  for x, c in enumerate(row.strip()) if c == "#"}

p1, p2 = 0, 0
for a in trees:
    for b in trees:
        if (d := b - a).real <= 0 or d.imag < 0: continue
        if a + d*1j in trees and b + d*1j in trees:
            p1 += d.imag == 0
            p2 += 1

print(p1)
print(p2)