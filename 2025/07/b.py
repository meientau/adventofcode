import fileinput
from collections import defaultdict


def output(line, beams):
    for i, c in enumerate(line):
        if i in beams:
            print('|', end='')
        else:
            print(c, end='')

    print()


beams = defaultdict(int)
totalsplits = 0
for line in fileinput.input():
    line = line.strip()

    if 'S' in line:
        beams[line.index('S')] = 1
        continue

    if '^' in line:
        splitters = set(i for i, c in enumerate(line) if c == '^')
        splitbeams = splitters & beams.keys()
        for i in splitbeams:
            beams[i-1] += beams[i]
            beams[i+1] += beams[i]
            beams[i] = 0

    output(line, beams)

print(f"{sum(beams.values())=}")
