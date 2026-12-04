barcodes = [r.strip() for r in open("d04.txt")]

def test(code):
    if (min_l := len(set(code) - {"?"})) <= 1: return 1

    pos = [(i, c) for i, c in enumerate(code) if c != "?"]
    for l in range(min_l, len(code) + 1):
        mods = {}
        if all(mods.setdefault(i % l, c) == c for i, c in pos):
            return l

print(sum(map(test, barcodes)))
print(test("".join(barcodes)))