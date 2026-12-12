import fileinput
from collections import namedtuple
from itertools import combinations
from pprint import pprint as p


Point = namedtuple('Point', list('xy'))
Rated = namedtuple('Rated', ['area', 'a', 'b'])

tiles = []
xs = set()
ys = set()
for line in fileinput.input():
    t = Point(*map(int, line.strip().split(',')))
    tiles.append(t)


top3 = list()
for a, b in combinations(tiles, 2):
    # TODO filter out rectangles that are not completely inside
    n = Rated(area(a, b), a, b)
