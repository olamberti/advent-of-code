barcodes = [r.strip() for r in open("d04.txt")]

def test(code):
    pos = [(i, c) for i, c in enumerate(code) if c != "?"]
    for l in range(1, len(code) + 1):
        mod = {}
        if all(mod.setdefault(i % l, c) == c for i, c in pos): return l

print(sum(map(test, barcodes)))
print(test("".join(barcodes)))