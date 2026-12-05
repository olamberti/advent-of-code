import re

buttons = re.findall(r'\[(.*?)\]', open("d05.txt").read())

def press(n, b):
    if b.isdigit(): return 10*n + int(b)
    if b[0] == "*": return n * int(b[1:])
    if b[0] == "/": return n // int(b[1:])
    if "->" in b:   return int(str(n).replace(*b.split("->")))
    if b == "oct":  return int(oct(n)[2:])
    if b == "bksp": return n // 10

# P1
res = {0}
for _ in range(3):
    res = {press(n, b) for n in res for b in buttons}
print(sum(res))

# P2
res, q = {0}, [0]
while q:
    n = q.pop()
    for b in buttons:
        if (m := press(n, b)) <= 9999 and m not in res:
            res.add(m)
            q.append(m)
print(sum(res))