import fileinput
import unittest
import sys

def progress(dial, value, zerocount):
    if value > 100:
        overflow = value // 100
        value -= 100 * overflow
        zerocount += overflow
    if value < -100:
        overflow = abs(value) // 100
        value += 100 * overflow
        zerocount += overflow

    if dial == 0 and value < 0:
        zerocount -= 1
    dial += value
    if dial < 1 or dial > 99:
        zerocount += 1
    dial %= 100
    return dial, zerocount

class ProgressTest(unittest.TestCase):
    def test_all_positive_right(self):
        dial, zerocount = progress(3, 3, 0)
        self.assertEqual(6, dial)
        self.assertEqual(0, zerocount)

    def test_all_positive_left(self):
        dial, zerocount = progress(10, -3, 0)
        self.assertEqual(7, dial)
        self.assertEqual(0, zerocount)

    def test_landing_zero_right(self):
        dial, zerocount = progress(97, 3, 0)
        self.assertEqual(0, dial)
        self.assertEqual(1, zerocount)

    def test_landing_zero_left(self):
        dial, zerocount = progress(3, -3, 0)
        self.assertEqual(0, dial)
        self.assertEqual(1, zerocount)

    def test_starting_zero_right(self):
        dial, zerocount = progress(0, 3, 0)
        self.assertEqual(3, dial)
        self.assertEqual(0, zerocount)

    def test_starting_zero_left(self):
        dial, zerocount = progress(0, -3, 0)
        self.assertEqual(97, dial)
        self.assertEqual(0, zerocount)

    def test_over_zero_right(self):
        dial, zerocount = progress(99, 3, 0)
        self.assertEqual(2, dial)
        self.assertEqual(1, zerocount)

    def test_over_zero_left(self):
        dial, zerocount = progress(1, -3, 0)
        self.assertEqual(98, dial)
        self.assertEqual(1, zerocount)

    def test_over_zero_right_thrice(self):
        dial, zerocount = progress(99, 303, 0)
        self.assertEqual(2, dial)
        self.assertEqual(4, zerocount)

    def test_over_zero_left_thrice(self):
        dial, zerocount = progress(1, -303, 0)
        self.assertEqual(98, dial)
        self.assertEqual(4, zerocount)

if len(sys.argv) == 2 and sys.argv[1] == "-t":
    del sys.argv[1]
    unittest.main()
else:
    dial = 50
    zerocount = 0
    for line in fileinput.input():
        value = int(line[1:]) * ("LR".index(line[0])*2 - 1)
        dial, zerocount = progress(dial, value, zerocount)

        print(f"{dial=} {zerocount=}")

print(f"{zerocount=}")
