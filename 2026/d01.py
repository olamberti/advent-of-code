ids = {}
for line in open("d01.txt"):
    id = int(line.strip())
    ids[id] = ids.get(id, 0) + 1

ids = sorted(ids.items(), key=lambda x: x[1], reverse=True)
print(ids[0][0] * ids[1][0] * ids[2][0])
print(ids[-1][0] * ids[-2][0] * ids[-3][0])