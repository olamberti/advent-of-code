barcodes = [r.strip() for r in open("d04.txt")]

def test(code):
    min_l = len(set(code) - {"?"})
    if min_l <= 1: return 1

    pos = [(i, c) for i, c in enumerate(code) if c != "?"]
    for l in range(min_l, len(code) + 1):
        mods = {}
        if all(mods.setdefault(i % l, c) == c for i, c in pos):
            return l

print(sum(test(code) for code in barcodes))
print(test("".join(code for code in barcodes)))