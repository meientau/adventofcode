import fileinput


ranges = set()
done_with_ranges = False
total_fresh = 0
for line in fileinput.input():
    line = line.strip()

    if not line:
        done_with_ranges = True
        continue

    if done_with_ranges:
        n = int(line)
        if any(n in r for r in ranges):
            total_fresh += 1

    else:
        a, b = line.split('-')
        ranges.add(range(int(a), int(b) + 1))


print(total_fresh)
