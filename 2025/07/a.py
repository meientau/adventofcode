import fileinput


def output(line, beams):
    for i, c in enumerate(line):
        if i in beams:
            print('|', end='')
        else:
            print(c, end='')

    print()


beams = set()
totalsplits = 0
for line in fileinput.input():
    line = line.strip()

    if 'S' in line:
        beams.add(line.index('S'))
        continue

    if '^' in line:
        splitters = set(i for i, c in enumerate(line) if c == '^')
        splitbeams = beams & splitters
        for i in splitbeams:
            beams.remove(i)
            beams.add(i-1)
            beams.add(i+1)
            totalsplits += 1

    output(line, beams)

print(f"{totalsplits=}")
