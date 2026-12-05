import unittest
from itertools import cycle, count


debug = False
base = "roygbv"
score = dict(zip(base[1:] + base[:1], count()))

def rearrange(program):
    program = sorted(program, key=lambda e: score[e], reverse=True)
    return "".join(program)

def runrobot(program):
    code = dict(list(zip(base, range(6))))
    pos = 0
    distance = 0
    program = rearrange(program)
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
    def test_rearrange(self):
        for program, out in [("vrvbvg", "rvvvbg"),
                             ("groovyyoyo", "rvgyyyoooo"),
                             ("roygbvroygbvroygbv", "rrrvvvbbbgggyyyooo"),]:
            self.assertEqual(out, rearrange(program))

    def test_small(self):
        for program, distance in [("vrvbvg", 33),
                                  ("groovyyoyo", 55),
                                  ("roygbvroygbvroygbv", 103),]:
            self.assertEqual(distance, runrobot(program))

    def test_input(self):
        with open("input.txt") as i:
            program = i.read().strip()
            self.assertEqual(5869, runrobot(program))


if __name__ == "__main__":
    unittest.main()
