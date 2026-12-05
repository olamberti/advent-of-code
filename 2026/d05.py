import re
import heapq as hq

buttons = re.findall(r'\[(.*?)\]', open("d05.txt").read())

def press(n, b):
    if b.isdigit():     # [A]
        return 10 * n + int(b)
    elif b[0] == "*":   # [*A]
        return n * int(b[1:])
    elif b[0] == "/":   # [/A]
        return n // int(b[1:])
    elif "->" in b:     # [A->B]
        a, _, c = b.partition("->")
        return int(str(n).replace(a, c))
    elif b == "oct":   # [oct]
        return int(oct(n)[2:])
    elif b == "bksp":   # [bksp]
        return n // 10
    return n

# P1
res = {0}
for _ in range(3):
    new_res = set()
    for n in res:
        for b in buttons:
            new_res.add(press(n, b))
    res = new_res
print(sum(res))

# P2
res, q = {0}, []
hq.heappush(q, 0)
while q:
    n = hq.heappop(q)
    for b in buttons:
        m = press(n, b)
        if m > 9999:
            continue
        if m not in res:
            res.add(m)
            hq.heappush(q, m)
print(sum(res))