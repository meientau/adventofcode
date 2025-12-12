import unittest
import sys

situation = [
    "..@@.@@@@.",
    "@@@.@.@.@@",
    "@@@@@.@.@@",
    "@.@@@@..@.",
    "@@.@@@@.@@",
    ".@@@@@@@.@",
    ".@.@.@.@@@",
    "@.@@@.@@@@",
    ".@@@@@@@@.",
    "@.@.@@@.@.",
]

solution = [
    "..xx.xx@x.",
    "x@@.@.@.@@",
    "@@@@@.x.@@",
    "@.@@@@..@.",
    "x@.@@@@.@x",
    ".@@@@@@@.@",
    ".@.@.@.@@@",
    "x.@@@.@@@@",
    ".@@@@@@@@.",
    "x.x.@@@.x.",
]


directions = [
    (-1, -1), (0, -1), (1, -1),
    (-1,  0),          (1,  0),
    (-1,  1), (0,  1), (1,  1),
]


def count_neighbours(field, u, v):
    total = 0
    for ou, ov in directions:
        ou += u
        ov += v
        if ou < 0 or ou >= len(field[0]) or ov < 0 or ov >= len(field):
            continue

        total += field[ov][ou] == '@'

    return total



def neighbour_count(field):
    counted_field = []
    for v, row in enumerate(field):
        counted_row = ''
        for u, c in enumerate(row):
            if c == '.':
                counted_row += c
                continue

            counted_row += str(count_neighbours(field, u, v))

        counted_field.append(counted_row)

    return counted_field


def filter_count(field):
    filtered_field = []
    for v, row in enumerate(field):
        filtered_row = ''
        for u, c in enumerate(row):
            if c == '.':
                filtered_row += '.'
                continue

            if c <= '3':
                filtered_row += 'x'
                continue

            filtered_row += '@'

        filtered_field.append(filtered_row)

    return filtered_field


class PaperTest(unittest.TestCase):
    def test_count0(self):
        self.assertEqual(0, count_neighbours(["."], 0, 0))

    def test_count2(self):
        self.assertEqual(2, count_neighbours(["..", "@@"], 0, 0))


    def test0(self):
        self.assertEqual(["...",
                          ".0.",
                          "..."], neighbour_count(["...",
                                                   ".@.",
                                                   "..."]))

    def test_all(self):
        field = filter_count(neighbour_count(situation))
        self.assertEqual(solution, filter_count(neighbour_count(situation)))
        self.assertEqual(13, sum(1 for x in ''.join(field)
                                 if x == 'x'))

if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            field = [row.strip() for row in f.readlines()]
            counted = neighbour_count(field)
            filtered = filter_count(counted)
            print(sum(1 for x in ''.join(filtered)
                      if x == 'x'))
    else:
        unittest.main()
