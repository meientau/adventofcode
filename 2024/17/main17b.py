from elf_computer import ElfComputer
import fileinput

program = []
for line in fileinput.input():
    if line.startswith("Program"):
        data = line.strip().split()[1]
        program = [int(v) for v in data.split(',')]
        break

first = None
try:
    for i in range(35164316, 99999999999):
        if not (i % 10000):
            print(".", end="", flush=True)
        cpu = ElfComputer(observe_self_replicant=True)
        cpu.a = i
        try:
            cpu.run(program)
            if cpu.output == program:
                if not first:
                    first = i
                print(f" {first=} {i=} ", end="")
        except StopIteration:
            continue
except KeyboardInterrupt:
    pass

print()
print(f"{first=} {i=}")
