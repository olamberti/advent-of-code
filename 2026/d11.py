import re

acc = 2026
for line in open("d11.txt"):
    ns = list(map(int, re.findall(r'-?\d+', line)))
    if ">" in line and acc <= ns[1]: continue
    if "<" in line and acc >= ns[1]: continue
    acc = ns[0] + (acc if "acc +" in line else -acc)

print(acc)

# p2 tbd