import fileinput
from functools import reduce

rows = []
for line in fileinput.input():
    rows.append(line.strip('\n'))

linelength = max(len(r) for r in rows)
rows = [row + " "*(linelength - len(row)) for row in rows]
cols = [''.join(row[i] for row in rows)
        for i, _ in enumerate(rows[0])]
cols.append("")

print("\n".join(cols))

def mul(a, b):
    return a * b

def add(a, b):
    return a + b

ops = {'+': add, '*': mul}
initial = {'+': 0, '*': 1}

op = None
total = 0
subtotal = None
for col in cols:
    col = col.strip()
    print(f"{col=}")

    if not col:
        if not op:
            continue

        total += subtotal
        print(f"{subtotal=}")
        subtotal = None
        continue

    n = col.strip('+*')

    if n != col:
        opsign = col[-1]
        op = ops[opsign]
        subtotal = initial[opsign]

    subtotal = op(subtotal, int(n))

print(f"{total=}")
