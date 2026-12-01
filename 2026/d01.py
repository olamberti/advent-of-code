from collections import defaultdict

ids = defaultdict(int)
for line in open("d01.txt"):
    ids[int(line.strip())] += 1

ids = sorted(ids.items(), key=lambda x: x[1], reverse=True)
p1 = ids[0][0] * ids[1][0] * ids[2][0]
p2 = ids[-1][0] * ids[-2][0] * ids[-3][0]
print(p1)
print(p2)