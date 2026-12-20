import re

# CSC 3201 - IRRIGATION MINI COMPILER
# Target machine: IRR-4 (exactly four registers)

REGS = ["R0", "R1", "R2", "R3"]

COST = {
    "READ": 5, "LOAD": 2, "STORE": 2,
    "LOADI": 1, "CMP": 1, "JZ": 1,
    "JMP": 1, "PUMP_ON": 3, "PUMP_OFF": 3,
    "HALT": 1
}

def parse(source):
    lines = [
        x.strip() for x in source.splitlines()
        if x.strip()
    ]
    pos = 0

    def block(stops):
        nonlocal pos
        result = []

        while pos < len(lines):
            line = lines[pos]
            if line in stops:
                break

            pos += 1

            if line.startswith("READ "):
                result.append(("READ", line[5:].strip()))

            elif line == "PUMP_ON":
                result.append(("PUMP_ON",))

            elif line == "PUMP_OFF":
                result.append(("PUMP_OFF",))

            elif line.startswith("IF "):
                m = re.fullmatch(
                    r"IF\s+(\w+)\s*(<=|>=|==|!=|<|>)"
                    r"\s*(-?\d+)\s+THEN", line
                )
                if not m:
                    raise SyntaxError("Invalid IF: " + line)

                variable, op, number = m.groups()
                yes = block({"ELSE", "END"})
                no = []

                if pos < len(lines) and lines[pos] == "ELSE":
                    pos += 1
                    no = block({"END"})

                if pos >= len(lines) or lines[pos] != "END":
                    raise SyntaxError("Missing END")
                pos += 1

                result.append(
                    ("IF", variable, op, int(number), yes, no)
                )

            else:
                raise SyntaxError("Invalid statement: " + line)

        return result

    tree = block(set())
    return tree

class Compiler:
    def __init__(self):
        self.code = []
        self.label_count = 0

    def label(self):
        self.label_count += 1
        return "L" + str(self.label_count)

    def emit(self, *instruction):
        self.code.append(instruction)

    def generate(self, nodes):
        for node in nodes:
            op = node[0]

            if op == "READ":
                self.emit("READ", node[1])

            elif op in ("PUMP_ON", "PUMP_OFF"):
                self.emit(op)

            elif op == "IF":
                _, var, relation, value, yes, no = node

                false_label = self.label()
                end_label = self.label()

                self.emit("LOAD", "R0", var)
                self.emit("LOADI", "R1", value)
                self.emit("CMP", relation, "R0", "R1")
                self.emit("JZ", false_label)

                self.generate(yes)
                self.emit("JMP", end_label)
                self.emit("LABEL", false_label)

                self.generate(no)
                self.emit("LABEL", end_label)

        self.emit("HALT")
        return self.code

def optimize(code):
    # Safe constant comparison folding.
    # Never removes READ or pump operations.
    result = []
    i = 0

    while i < len(code):
        if i + 2 < len(code):
            a, b, c = code[i:i+3]

            if (
                a[0] == "LOADI" and
                b[0] == "LOADI" and
                c[0] == "CMP"
            ):
                x, y = a[2], b[2]
                op = c[1]
                value = {
                    "<": x < y,
                    ">": x > y,
                    "<=": x <= y,
                    ">=": x >= y,
                    "==": x == y,
                    "!=": x != y
                }[op]
                result.append(("CONST_BOOL", value))
                i += 3
                continue

        result.append(code[i])
        i += 1

    # This conservative pass retains all observable operations.
    return result

class Simulator:
    def __init__(self, sensors):
        self.reg = {r: 0 for r in REGS}
        self.memory = {}
        self.sensors = {
            k: list(v) for k, v in sensors.items()
        }
        self.read_index = {}
        self.actions = []
        self.count = 0
        self.cost = 0
        self.flag = False

    def run(self, code):
        labels = {
            x[1]: i for i, x in enumerate(code)
            if x[0] == "LABEL"
        }

        pc = 0
        while pc < len(code):
            ins = code[pc]
            op = ins[0]

            self.count += 1
            self.cost += COST.get(op, 0)

            if op == "READ":
                name = ins[1]
                index = self.read_index.get(name, 0)
                values = self.sensors[name]

                if index >= len(values):
                    raise RuntimeError(
                        "Missing sensor value: " + name
                    )

                self.memory[name] = values[index]
                self.read_index[name] = index + 1

            elif op == "LOAD":
                self.reg[ins[1]] = self.memory[ins[2]]

            elif op == "LOADI":
                self.reg[ins[1]] = ins[2]

            elif op == "CMP":
                a = self.reg[ins[2]]
                b = self.reg[ins[3]]
                relation = ins[1]

                self.flag = {
                    "<": a < b,
                    ">": a > b,
                    "<=": a <= b,
                    ">=": a >= b,
                    "==": a == b,
                    "!=": a != b
                }[relation]

            elif op == "JZ":
                if not self.flag:
                    pc = labels[ins[1]]
                    continue

            elif op == "JMP":
                pc = labels[ins[1]]
                continue

            elif op == "PUMP_ON":
                self.actions.append("PUMP_ON")

            elif op == "PUMP_OFF":
                self.actions.append("PUMP_OFF")

            elif op == "HALT":
                break

            elif op == "LABEL":
                pass

            pc += 1

        return {
            "actions": self.actions,
            "instructions": self.count,
            "cost": self.cost,
            "sensor_reads": sum(self.read_index.values())
        }

PROGRAMS = {
    "P1": """
READ moisture
IF moisture < 30 THEN
    PUMP_ON
ELSE
    PUMP_OFF
END
""",
    "P2": """
READ temperature
IF temperature > 35 THEN
    PUMP_ON
ELSE
    PUMP_OFF
END
""",
    "P3": """
READ moisture
READ temperature
IF moisture < 25 THEN
    PUMP_ON
ELSE
    IF temperature > 40 THEN
        PUMP_ON
    ELSE
        PUMP_OFF
    END
END
""",
    "P4": """
READ moisture
READ temperature
IF moisture < 40 THEN
    PUMP_ON
ELSE
    IF temperature < 20 THEN
        PUMP_OFF
    ELSE
        PUMP_ON
    END
END
""",
    "P5": """
READ moisture
IF moisture < 50 THEN
    PUMP_ON
ELSE
    PUMP_OFF
END
"""
}

INPUTS = {
    "P1": {"moisture": [20]},
    "P2": {"temperature": [40]},
    "P3": {"moisture": [30], "temperature": [45]},
    "P4": {"moisture": [50], "temperature": [25]},
    "P5": {"moisture": [60]}
}

def run_compiler():
    print("CSC 3201 - IRRIGATION COMPILER")
    print("Target: IRR-4 | Registers:", REGS)

    for name, source in PROGRAMS.items():
        tree = parse(source)

        compiler = Compiler()
        original = compiler.generate(tree)

        optimized = optimize(original)

        before = Simulator(INPUTS[name]).run(original)
        after = Simulator(INPUTS[name]).run(optimized)

        print("\nTEST:", name)
        print("Target instructions:", len(original))
        print("Optimized instructions:", len(optimized))
        print("Before:", before)
        print("After:", after)
        print("Pump logs match:",
              before["actions"] == after["actions"])

        assert before["actions"] == after["actions"]

if __name__ == "__main__":
    run_compiler()
