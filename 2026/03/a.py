import unittest

debug = False

def count_squares(*map):
    tally = 0
    h = len(map)
    w = len(map[0])
    for v in range(h-1):
        for u in range(w-1):
            for i in range(1, min(h-v, w-u)):
                if "#" == map[v][u] == map[v+i][u] == map[v][u+i] == map[v+i][u+i]:
                    if debug: print(f"{u=} {v=} {i=}")
                    tally += 1

    return tally


class SquareCountTest(unittest.TestCase):
    def test_small_1(self):
        self.assertEqual(1,
                         count_squares("#.###",
                                       ".##.#",
                                       "##.##",
                                       ".#.#.",
                                       ".##.#"))

    def test_small_2(self):
        self.assertEqual(2,
                         count_squares("#...#..",
                                       ".......",
                                       "..#...#",
                                       ".......",
                                       "#...#..",
                                       ".......",
                                       "..#...#"))

        self.assertEqual(2,
                         count_squares(".##..",
                                       ".##.#",
                                       ".....",
                                       "#.##.",
                                       "..##."))

    def test_small_5(self):
        self.assertEqual(5,
                         count_squares("#.#.#",
                                       ".....",
                                       "#.#.#",
                                       ".....",
                                       "#.#.#"))

    def test_small_30(self):
        self.assertEqual(30,
                         count_squares("#####",
                                       "#####",
                                       "#####",
                                       "#####",
                                       "#####"))

    def test_big(self):
        with open("input.txt") as i:
            map = [line.strip() for line in i.readlines()]
            self.assertEqual(329,
                             count_squares(*map))



if __name__ == "__main__":
    unittest.main()
