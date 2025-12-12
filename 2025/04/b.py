import sys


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
            if c in '.x':
                counted_row += '.'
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

            if c == '.' or c <= '3':
                filtered_row += 'x'
                continue

            filtered_row += '@'

        filtered_field.append(filtered_row)

    return filtered_field


with open(sys.argv[1]) as f:
    original = [row.strip() for row in f.readlines()]
    field = original
    n = 0
    while True:
        counted = neighbour_count(field)
        filtered = filter_count(counted)
        with open(f"out/stage{n:05}.txt", "w") as o:
            print('\n'.join(filtered), file=o)

        if filtered == field:
            break

        n += 1
        field = filtered


    before = ''.join(original).count('@')
    after = ''.join(field).count('@')
    print(before - after)



# 8538
# real	0m1.262s
