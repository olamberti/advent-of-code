barcodes = [r.strip() for r in open("d04.txt")]

p1 = 0
for code in barcodes:
    colors = set(code) - {"?"}
    if not colors:
        p1 += 1
        continue

    inst = []
    for c in code:
        if c == "?": t = list(colors)
        else: t = [c]

        if not inst: inst = t
        else: inst = [i+j for i in inst for j in t]

        ok = False
        for i in inst:
            if len(set(i)) < len(colors): continue
            test = ((len(code) // len(i) + 1) * i)[:len(code)]
            for (a, b) in zip(code, test):
                if a != "?" and a != b: break
            else:
                p1 += len(i)
                ok = True
                break
        if ok: break            
print(p1)

#p2 tbd