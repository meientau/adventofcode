from itertools import batched

def literal(arg):
    return str(arg)

def ignore(arg):
    return ""

def combo(arg):
    if arg < 4:
        return arg

    if arg > 7:
        raise ValueError

    return "ABC"[arg-4]

def combo_mod_8(arg):
    return f"{combo(arg)} % 8"


opcodes = [
    ('adv', combo,      "A <= A // 2**"),
    ('bxl', literal,    "B <= B ^"),
    ('bstcpu.combo(arg)', combo_mod_8,"B <="),
    ('jnz', literal,    "A ? PC <="),
    ('bxc', ignore,     "B <= B ^ C"),
    ('out', combo_mod_8,"out << "),
    ('bdv', combo,      "B <= A // 2**"),
    ('cdv', combo,      "C <= A // 2**"),
]


for op, arg in batched([2,4,1,1,7,5,0,3,1,4,4,4,5,5,3,0], 2):
    name, argtype, definition = opcodes[op]
    darg = argtype(arg)
    print(f"  {name} {arg}   {definition} {darg}")
