import unittest
import sys
import fileinput
from itertools import batched


def evaluate(samples):
    return sum(sum(getids(unfold(sample.strip())))
               for sample in samples.split(",")
               if sample.strip())


def unfold(sample):
    a, b = sample.split("-")
    return range(int(a), int(b) + 1)


def is_valid_id(candidate):
    s = str(candidate)          # 111
    size = len(s)               # 3
    for i in range(1, 1 + size // 2):  # [1]
        print(f"{size%i=}")
        if size % i:               # no
            continue

        key = s[:i]          # "1"
        valid = True
        for batch in batched(s, i):  # ["1", "1", "1"]
            if key != ''.join(batch):
                print(f"{key=} {''.join(batch)=} {batch=}")
                valid = False
                break

        if valid:
            return True

    return False


def getids(samplerange):
    return [x for x in samplerange if is_valid_id(x)]


class RangeTest(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(is_valid_id(11))
        self.assertTrue(is_valid_id(22))
        self.assertTrue(is_valid_id(123123))
        self.assertFalse(is_valid_id(123124))
        self.assertFalse(is_valid_id(123321))

    def test_valid_b(self):
        self.assertTrue(is_valid_id(111))
        self.assertTrue(is_valid_id(232323))
        self.assertTrue(is_valid_id(123123123123))
        self.assertFalse(is_valid_id(12121))
        self.assertFalse(is_valid_id(123321))

    def test_unfold(self):
        sample = "11-22"
        self.assertEqual(12, len(unfold(sample)))
        self.assertEqual(33, sum(getids(unfold(sample))))

    def test_combine(self):
        self.assertEqual(4174379265, evaluate(
            "11-22,95-115,998-1012,1188511880-1188511890,"
            "222220-222224,1698522-1698528,446443-446449,"
            "38593856-38593862,565653-565659,824824821-824824827,"
            "2121212118-2121212124"))


if sys.argv[1] == "-t":
    del sys.argv[1]
    unittest.main()
else:
    for sample in fileinput.input():
        print(f"{evaluate(sample)=}")


# Took way too long. There must be a better solution.
