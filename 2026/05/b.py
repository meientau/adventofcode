import unittest
import re
from itertools import product, chain


def clamp(new, accu):
    return accu if new > 9999 else new

def make_append(digit):
    def append_digit(accu):
        return clamp(int(str(accu) + str(digit)), accu)

    return append_digit


def make_times(digit):
    def times_digit(accu):
        return clamp(accu * digit, accu)

    return times_digit


def make_divide(digit):
    def divide_digit(accu):
        return int(accu // digit)

    return divide_digit


def make_replacer(button):
    a, b = button.split('->')
    def replacer(accu):
        return clamp(int(str(accu).replace(a, b)), accu)

    return replacer


def octa(accu):
    return int(str(oct(accu))[2:])


def bksp(accu):
    if accu < 10:
        return 0

    return int(str(accu)[:-1])


def interpret(sequence):
    events = []
    for button in re.split(r'[\[\]]+', sequence):
        if button.isdigit():
            events.append(make_append(int(button)))

        if button.startswith('*'):
            events.append(make_times(int(button[1:])))

        if button.startswith('/'):
            events.append(make_divide(int(button[1:])))

        if button == 'oct':
            events.append(octa)

        if '->' in button:
            events.append(make_replacer(button))

        if button == 'bksp':
            events.append(bksp)

    return events


cache = dict()
def evaluate_inner(events, accu=0):
    if not events:
        return accu

    hash = "".join(str(e) for e in events) + str(accu)
    if hash in cache:
        return cache[hash]

    accu = events[0](accu)

    cache[hash] = accu
    return evaluate_inner(events[1:], accu)


def evaluate(sequence):
    events = interpret(sequence)
    return evaluate_inner(events)

def unfold(have_keys, limit=4):
    keys = interpret(have_keys.replace(' ', ''))

    all_numbers = set()
    for length in range(limit+1):
        for sequence in product(*([keys] * length)):
            all_numbers.add(evaluate_inner(sequence))
        print(cache)


    return sum(all_numbers)


class MicrowavetTest(unittest.TestCase):
    def test_interpret_digit(self):
        append_nine = interpret("[9]")[0]
        self.assertEqual(9, append_nine(0))
        self.assertEqual(19, append_nine(1))

    def test_interpret_times(self):
        times = interpret("[*3]")[0]
        self.assertEqual(0, times(0))
        self.assertEqual(15, times(5))

    def test_interpret_divide(self):
        divide = interpret("[/7]")[0]
        self.assertEqual(0, divide(0))
        self.assertEqual(1, divide(7))
        self.assertEqual(2, divide(15))
        self.assertEqual(3, divide(25))


    def test_interpret_oct(self):
        self.assertEqual(octa, interpret("[oct]")[0])

    def test_interpret_bksp(self):
        self.assertEqual(bksp, interpret("[bksp]")[0])

    def test_interpret_replace(self):
        replacer = interpret("1->8")[0]
        self.assertEqual(2808, replacer(2101))


    # 0: (no buttons pushed)
    def test_0(self):
        self.assertEqual(0, evaluate(""))

    # 1: [9][oct][bksp]
    def test_1(self):
        self.assertEqual(1, evaluate("[9][oct][bksp]"))

    # 2: [9][/2][/2]
    def test_2(self):
        self.assertEqual(2, evaluate("[9][/2][/2]"))

    # 4: [9][/2]
    def test_4(self):
        self.assertEqual(4, evaluate("[9][/2]"))

    # 5: [9][oct][/2]
    def test_5(self):
        self.assertEqual(5, evaluate("[9][oct][/2]"))

    # 8: [9][*9][bksp]

    # 9: [9]
    def test_9(self):
        self.assertEqual(9, evaluate("[9]"))

    # 11: [9][oct]
    def test_9(self):
        self.assertEqual(11, evaluate("[9][oct]"))

    # 13: [9][oct][oct]
    def test_13(self):
        self.assertEqual(13, evaluate("[9][oct][oct]"))

    # 36: [9][/2][*9]
    def test_36(self):
        self.assertEqual(36, evaluate("[9][/2][*9]"))

    # 40: [9][*9][/2]
    def test_40(self):
        self.assertEqual(40, evaluate("[9][*9][/2]"))

    # 49: [9][9][/2]
    # 81: [9][*9]
    def test_9times9(self):
        self.assertEqual(81, evaluate("[9][*9]"))

    # 89: [9][*9][1->9]
    def test_89(self):
        self.assertEqual(89, evaluate("[9][*9][1->9]"))

    # 99: [9][9]
    def test_99(self):
        self.assertEqual(99, evaluate("[9][9]"))

    # 119: [9][oct][9]
    # 121: [9][*9][oct]
    # 143: [9][9][oct]
    # 729: [9][*9][*9]
    def test_9times9times9(self):
        self.assertEqual(729, evaluate("[9][*9][*9]"))

    # 819: [9][*9][9]
    def test_819(self):
        self.assertEqual(819, evaluate("[9][*9][9]"))

    # 891: [9][9][*9]
    def test_891(self):
        self.assertEqual(891, evaluate("[9][9][*9]"))

    # 999: [9][9][9]
    def test_999(self):
        self.assertEqual(999, evaluate("[9][9][9]"))


    def test_unfold_limited(self):
        self.assertEqual(4268, unfold("[9] [*9] [/2] [1->9] [oct] [bksp]", 3))

    def test_unfold(self):
        self.assertEqual(35332647, unfold("[9] [*9] [/2] [1->9] [oct] [bksp]"))

    def test_big_limited(self):
        with open("input.txt") as i:
            self.assertEqual(15355, unfold(i.read().strip(), 3))

    def test_big(self):
        with open("input.txt") as i:
            self.assertEqual(15355, unfold(i.read().strip()))


if __name__ == "__main__":
    unittest.main()
