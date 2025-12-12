import fileinput
from collections import namedtuple
from pprint import pprint as p
from functools import reduce
from operator import mul

Junction = namedtuple('Junction', list('xyz'))
Rating = namedtuple('Rating', list('dab'))


def readinput():
    junctions = set()
    for line in fileinput.input():
        junctions.add(Junction(*map(int, line.strip().split(','))))
    return junctions


def distance(a, b):
    return ((a.x-b.x)**2 + (a.y-b.y)**2 + (a.z-b.z)**2)**.5


def evaluate(a, b):
    a, b = min(a,b), max(a,b)
    return Rating(distance(a, b), a, b)


junctions = readinput()

is_big = len(junctions) > 50

skim_limit = 1000 if is_big else 10

distances = sorted(set(evaluate(a, b)
                       for a in junctions
                       for b in junctions
                       if a != b))

first1k = distances[:skim_limit]

circuits = dict()
for d, a, b in first1k:
    cs = []
    if a in circuits:
        cs.append(circuits[a])
    if b in circuits:
        cs.append(circuits[b])

    if not cs:
        c = [a, b]
    elif len(cs) == 1:
        c, = cs
        c.append(a)
        c.append(b)
    else:
        ca, cb = cs
        if ca == cb:
            continue

        c = ca + cb

    c = sorted(set(c))
    for n in c:
        circuits[n] = c

if not is_big:
    p(circuits)

cs = list()
for c in circuits.values():
    if c not in cs:
        cs.append(c)
lengths = [len(c) for c in cs]
biggest = sorted(lengths, reverse=True)[:3]
product = reduce(mul, biggest)
print(f"{product=}")
