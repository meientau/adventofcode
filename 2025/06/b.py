import fileinput
from functools import reduce

rows = []
for line in fileinput.input():
    rows.append(line.strip('\n'))

linelength = max(len(r) for r in rows)
rows = [row + " "*(linelength - len(row)) for row in rows]
cols = [''.join(row[i] for row in rows)
        for i, _ in enumerate(rows[0])]

print("\n".join(cols))

def prod(a, b):
    return a * b

ops = {'+': sum, '*': prod}

numbers = []
op = None
total = 0
for col in cols:
    col = col.strip()

    if not col:
        if not numbers or not op:
            continue

        total += reduce(op, numbers, initial=0)
        numbers = []
        continue

    n = col.strip('+*')

    if n != col:
        op = ops[col[-1]]

    numbers.append(int(n.strip()))

print(f"{total=}")
