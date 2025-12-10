import unittest


def joltage_slow(battery):
    maximum = 0
    while battery:
        first_digit = battery[0]
        battery = battery[1:]
        for second_digit in battery:
            n = int(first_digit + second_digit)
            if n > maximum:
                maximum = n

    return maximum

def joltage(battery):
    first_digit = max(battery[:-1])
    where = battery.index(first_digit)
    second_digit = max(battery[where+1:])
    j = int(first_digit + second_digit)
    if j != joltage_slow(battery):
        print(f"{first_digit=} {where=} {second_digit=}")
        print(battery)
    return j


def joltageb(battery):
    total = ''
    where = 0
    for j in range(12):
        if j == 11:
            d = max(battery[where:])
        else:
            d = max(battery[where:-11+j])

        total += d
        where = where + battery[where:].index(d) + 1
    return int(total)

class JoltageTest(unittest.TestCase):
    def test1(self):
        self.assertEqual(98, joltage("987654321111111"))

    def test2(self):
        self.assertEqual(89, joltage("811111111111119"))

    def test3(self):
        self.assertEqual(78, joltage("234234234234278"))

    def test4(self):
        self.assertEqual(92, joltage("818181911112111"))

    def test1b(self):
        self.assertEqual(987654321111, joltageb("987654321111111"))

    def test2b(self):
        self.assertEqual(811111111119, joltageb("811111111111119"))

    def test3b(self):
        self.assertEqual(434234234278, joltageb("234234234234278"))

    def test4b(self):
        self.assertEqual(888911112111, joltageb("818181911112111"))


if __name__ == "__main__":
    unittest.main()
