ids = {}
for i in map(int, open("d01.txt")):
    ids[i] = ids.get(i, 0) + 1

ids = sorted(ids, key=ids.get, reverse=True)
print(ids[0] * ids[1] * ids[2])
print(ids[-1] * ids[-2] * ids[-3])