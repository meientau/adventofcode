import fileinput


ranges = []
for line in fileinput.input():
    line = line.strip()

    if not line:
        break

    a, b = line.split('-')
    ranges.append(range(int(a), int(b) + 1))

ranges = sorted(ranges, key=lambda r: r[0])
done = []
while len(ranges) > 1:
    a = ranges[0]
    b = ranges[1]

    print(f"{done=} {ranges=} {a[-1]=} {b[0]=}")
    if a[-1] >= b[0]:
        ranges[0:2] = [range(a[0], max(a[-1], b[-1])+1)]
    else:
        done.append(a)
        del ranges[0]

done += ranges
print(done)
print(sum(r[-1]-r[0]+1 for r in done))
