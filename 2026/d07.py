inst = open("d07.txt").read().splitlines()

pos, q = {}, [i for i in inst]

while "SHOVEL" not in pos:
    r = q.pop(0)
    i = r.split()
    if "at" in i:
        pos[i[0]] = (*map(int, i[-1].split(",")),)
    elif "from" in i and i[-1] in pos:
        rel = (*map(int, i[2].split(",")),)
        pos[i[0]] = tuple(a + b for a, b in zip(pos[i[-1]], rel))
    elif "between" in i and i[-3] in pos and i[-1] in pos:
        pos[i[0]] = tuple((a + b) // 2 for a, b in zip(pos[i[-3]], pos[i[-1]]))
    else:
        q.append(r)

print(*pos["SHOVEL"],sep=",")
# p2 tbd