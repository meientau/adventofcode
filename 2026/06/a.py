import unittest
from collections import defaultdict

class Links:
    def __init__(self):
        self.all = defaultdict(set)

    def add(self, instruction):
        a, rest = instruction.split("-")
        for b in rest.split(","):
            self.all[a].add(b)
            self.all[b].add(a)

    def get_size(self):
        return len(self.all)

    def remove_one_layer(self):
        to_delete = set()

        for key, links in self.all.items():
            if len(links) < 4:
                to_delete.add(key)

        for key in to_delete:
            del self.all[key]

        for links in self.all.values():
            links -= to_delete

        return to_delete

    def whittle_down(self, limit=None):
        to_delete = None
        for i in range(limit or len(self.all)):
            to_delete = self.remove_one_layer()
            if len(self.all) == 1:
                break

        return list(self.all.keys())[0]


def get_sample():
    with open("input.txt") as i:
        return i.readlines()


class NetTest(unittest.TestCase):
    def test_one_link(self):
        links = Links()
        links.add("6-9,8")
        self.assertEqual(3, links.get_size())

    def test_small_map(self):
        sample = ["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]
        links = Links()
        for instruction in sample:
            links.add(instruction)

        self.assertEqual(9, links.get_size())
        last = links.whittle_down(1)
        self.assertEqual(1, links.get_size())
        self.assertEqual("6", last)

    def test_big_map(self):
        sample = get_sample()
        links = Links()
        for instruction in sample:
            links.add(instruction.strip())

        self.assertEqual(1681, links.get_size())
        links.whittle_down(1)
        self.assertEqual(1521, links.get_size())
        links.whittle_down(1)
        self.assertEqual(1369, links.get_size())
        last = links.whittle_down()
        self.assertEqual(1, links.get_size())
        self.assertEqual("849", last)


if __name__ == "__main__":
    unittest.main()
