import fileinput
from collections import namedtuple


Point = namedtuple('Point', list('xy'))

tiles = []
for line in fileinput.input():
    tiles.append(Point(*map(int, line.strip().split(','))))

maxarea = 0
for a in tiles:
    for b in tiles:
        if a == b:
            continue

        area = abs(b.x - a.x + 1) * abs(b.y - a.y + 1)
        maxarea = max(maxarea, area)

print(f"{maxarea=}")
