barcodes = [r.strip() for r in open("d04.txt")]

def test(code):
    min_l = len(set(code) - {"?"})
    if min_l <= 1: return 1

    pos = {}
    for i, c in enumerate(code):
        pos.setdefault(c, []).append(i)
    for l in range(min_l, len(code) + 1):
        mods = {}
        for c, ind in pos.items():
            if c == "?": continue
            for i in ind:
                mods.setdefault(i % l, set()).add(c)
        if all(len(s) == 1 for s in mods.values()):
            return l
    return len(code)

print(sum(test(code) for code in barcodes))
print(test("".join(code for code in barcodes)))