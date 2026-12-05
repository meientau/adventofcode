import unittest
from functools import total_ordering

debug = False


@total_ordering
class Tree:
    def __init__(self, u, v):
        self.u = u
        self.v = v

    def rotate(self):
        return Tree(-self.v, self.u)

    def __sub__(self, other):
        return Tree(self.u - other.u, self.v - other.v)

    def __add__(self, other):
        return Tree(self.u + other.u, self.v + other.v)

    def __lt__(self, other):
        return self.u < other.u or self.u == other.u and self.v < other.v

    def __eq__(self, other):
        return self.u == other.u and self.v == other.v

    def __hash__(self):
        return self.u + 13 * self.v

    def __str__(self):
        return f"Tree({self.u=},{self.v=})"

    def __repr__(self):
        return str(self)


def get_trees(*map):
    h = len(map)
    w = len(map[0])
    trees = set()
    for v in range(h):
        for u in range(w):
            if map[v][u] == "#":
                trees.add(Tree(u, v))

    return trees

def count_squares(*map):
    trees = get_trees(*map)
    if debug: print(trees)
    tally = 0
    for tree_1 in trees:
        for tree_2 in trees:
            if tree_1 == tree_2:
                continue

            tree_offset = tree_2 - tree_1
            if tree_offset.u <= 0 or tree_offset.v < 0:
                continue

            tree_offset = tree_offset.rotate()
            if tree_1 + tree_offset in trees and tree_2 + tree_offset in trees:
                if debug:
                    print(f"{tree_1} {tree_2} {tree_offset} {tree_1 + tree_offset} {tree_2 + tree_offset}")
                tally += 1

    return tally


class SquareCountTest(unittest.TestCase):
    def test_get_tress(self):
        self.assertEqual(set([Tree(0,0), Tree(3,1), Tree(2,2)]),
                         get_trees("#...",
                                   "...#",
                                   "..#."))

    def test_tree_sub(self):
        self.assertEqual(Tree(2, 1), Tree(5, 5) - Tree(3, 4))

    def test_tree_add(self):
        self.assertEqual(Tree(2, 9), Tree(5, 5) + Tree(-3, 4))

    def test_tree_rotate(self):
        self.assertEqual(Tree(-1, 3), Tree(3, 1).rotate())
        self.assertEqual(Tree(-3, -1), Tree(-1, 3).rotate())
        self.assertEqual(Tree(1, -3), Tree(-3, -1).rotate())
        self.assertEqual(Tree(3, 1), Tree(1, -3).rotate())


    def test_small_1(self):
        self.assertEqual(5,
                         count_squares("#.###",
                                       ".##.#",
                                       "##.##",
                                       ".#.#.",
                                       ".##.#"))

    def test_small_2(self):
        self.assertEqual(6,
                         count_squares("..#....",
                                       "....#..",
                                       ".#....#",
                                       "...#...",
                                       "#....#.",
                                       "..#....",
                                       "....#.."))

    def test_small_30(self):
        self.assertEqual(196,
                         count_squares("#######",
                                       "#######",
                                       "#######",
                                       "#######",
                                       "#######",
                                       "#######",
                                       "#######"))

    def test_big(self):
        with open("input.txt") as i:
            map = [line.strip() for line in i.readlines()]
            self.assertEqual(1622,
                             count_squares(*map))



if __name__ == "__main__":
    unittest.main()
