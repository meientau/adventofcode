import unittest
from itertools import cycle

debug = False

def check(incomplete, pattern):
    for a, b in zip(incomplete, cycle(pattern)):
        if a != b and a != '?':
            return False

    return True


def fill(incomplete, length):
    pattern = [None] * length
    for i, c in enumerate(incomplete):
        have = pattern[i % length]
        if have and have != c and c != '?':
            if debug:
                print(f"{incomplete=} {length=} {i=} {pattern=} {have=} {c=}")
            return None

        if c == '?':
            continue

        pattern[i % length] = c

    return "".join([c or 'r' for c in pattern])


def get_barcode(incomplete):
    for i in range(1, len(incomplete)+1):
        pattern = fill(incomplete, i)
        if pattern:
            return pattern

    return None


class BarcodeTest(unittest.TestCase):
    def test_check(self):
        self.assertTrue(check("?rv", "vr"))
        self.assertFalse(check("rrv", "vr"))

    def test_fill(self):
        self.assertEqual(None, fill("o??v???y", 1))
        self.assertEqual(None, fill("o??v???y", 2))
        self.assertEqual(None, fill("o??v???y", 3))
        self.assertEqual(None, fill("o??v???y", 4))
        self.assertEqual("oryvr", fill("o??v???y", 5))
        self.assertEqual("oyrvrr", fill("o??v???y", 6))
        self.assertEqual(None, fill("o??v???y", 7))
        self.assertEqual("orrvrrry", fill("o??v???y", 8))

    def test_long3(self):
        self.assertEqual("rgb", get_barcode("rgbrgbrgbr"))

    def test_short3(self):
        self.assertEqual("vr", get_barcode("?rv"))

    def test_5(self):
        self.assertEqual("oryvr", get_barcode("o??v???y"))

    def test_4(self):
        self.assertEqual("rvbg", get_barcode("??bg?v??"))

    def test_1(self):
        self.assertEqual("b", get_barcode("??b?????"))

    def test_0(self):
        self.assertEqual("r", get_barcode("???"))


    def test_big(self):
        tally = 0
        with open("input.txt") as i:
            for incomplete in i:
                incomplete = incomplete.strip()
                try:
                    tally += len(get_barcode(incomplete))
                except TypeError:
                    print(f"{tally=} {incomplete=} {get_barcode(incomplete)=}")
                    raise

        self.assertEqual(7936, tally)





if __name__ == "__main__":
    unittest.main()
