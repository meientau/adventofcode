import itertools
from pprint import pprint


class ElfComputer():
    ops = list()

    def __init__(self, observe_self_replicant=False):
        self.pc = 0
        self.a = 0
        self.b = 0
        self.c = 0
        self.output = list()
        self.observe_self_replicant = observe_self_replicant

    def run(self, program):
        self.program = program
        while 0 <= self.pc < len(program):
            instruction = program[self.pc]
            argument = program[self.pc+1]
            self.pc += 2
            self.ops[instruction].execute(argument, self)

    def combo(self, argument):
        if argument < 4:
            return argument

        if argument > 7:
            raise ValueError

        return [self.a, self.b, self.c, 0][argument-4]


def static_init(cls):
    if getattr(cls, "register", None):
        cls.register()
    return cls


class Operation():
    @classmethod
    def register(cls):
        setattr(ElfComputer, cls.__name__.lower(), len(ElfComputer.ops))
        ElfComputer.ops.append(cls())


@static_init
class Adv(Operation):
    def execute(self, arg, cpu):
        cpu.a //= 2**cpu.combo(arg)


@static_init
class Bxl(Operation):
    def execute(self, arg, cpu):
        cpu.b ^= arg


@static_init
class Bst(Operation):
    def execute(self, arg, cpu):
        cpu.b = cpu.combo(arg) % 8


@static_init
class Jnz(Operation):
    def execute(self, arg, cpu):
        if cpu.a:
            cpu.pc = arg


@static_init
class Bxc(Operation):
    def execute(self, arg, cpu):
        cpu.b ^= cpu.c


@static_init
class Out(Operation):
    def execute(self, arg, cpu):
        arg = cpu.combo(arg) % 8
        if (cpu.observe_self_replicant
            and len(cpu.output) < len(cpu.program)
            and arg != cpu.program[len(cpu.output)]):
            raise StopIteration
        cpu.output.append(arg)


@static_init
class Bdv(Operation):
    def execute(self, arg, cpu):
        cpu.b = cpu.a // 2**cpu.combo(arg)


@static_init
class Cdv(Operation):
    def execute(self, arg, cpu):
        cpu.c = cpu.a // 2**cpu.combo(arg)


if __name__ == '__main__':
    import fileinput
    import re

    parser = re.compile(r"(Register (?P<register>[ABC])|(?P<program>Program)):"
                        r"\s*(?P<data>[0-9,]+)")

    cpu = ElfComputer()
    for line in fileinput.input():
        line = line.strip()
        match = parser.match(line)
        if not match:
            continue

        data = [int(v) for v in match.group('data').split(',')]
        if match.group('register'):
            cpu.__dict__[match.group('register').lower()] = data[0]
            print(f"setting {match.group('register').lower()} to {data[0]}")
            continue

        if match.group('program'):
            print(f"running {data}")
            cpu.run(data)
            continue

    print(','.join([str(v) for v in cpu.output]))
