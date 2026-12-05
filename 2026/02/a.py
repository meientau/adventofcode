import unittest
from itertools import cycle, count


debug = False


def runlazyrobot(program):
    cycler = zip(cycle("oygbvr"), count(1))
    for c in program:
        for p, n in cycler:
            if debug: print(f"{c=} {p=} {n=}")
            if p == c:
                break

    return n


def runrobot(program):
    code = dict(list(zip("roygbv", range(6))))
    pos = 0
    distance = 0
    for c in program:
        upcoming = code[c] - pos
        if upcoming == 0:
            upcoming = 6
        if upcoming < 0:
            upcoming += 6
        distance += upcoming
        pos = (pos + upcoming) % 6
        if debug: print(f"{c=} {upcoming=} {distance=} {pos=}")

    return distance


class RobotTest(unittest.TestCase):
    def test_small_lazy(self):
        for program, distance in [("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35),]:
            self.assertEqual(distance, runlazyrobot(program))

    def test_small(self):
        for program, distance in [("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35),]:
            self.assertEqual(distance, runrobot(program))

    def test_input(self):
        with open("input.txt") as i:
            program = i.read().strip()
            self.assertEqual(3505, runrobot(program))


if __name__ == "__main__":
    unittest.main()
