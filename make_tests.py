import os
from compiler import parse, Compiler, optimize, Simulator, REGS

TEST_INPUTS = {
    "test1.ir": {"moisture": [20]},
    "test2.ir": {"temperature": [40]},
    "test3.ir": {"moisture": [30], "temperature": [45]},
    "test4.ir": {"moisture": [50], "temperature": [25]},
    "test5.ir": {"moisture": [60]},
}

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    tests_dir = os.path.join(base_dir, "tests")
    lines = [
        "CSC 3201 - IRRIGATION COMPILER TEST RESULTS",
        f"Target: IRR-4 | Registers: {REGS}",
        "=" * 55,
    ]

    for fname, sensors in TEST_INPUTS.items():
        path = os.path.join(tests_dir, fname)
        with open(path, "r", encoding="utf-8") as f:
            source = f.read()

        tree = parse(source)
        original = Compiler().generate(tree)
        optimized = optimize(original)

        before = Simulator(sensors).run(original)
        after = Simulator(sensors).run(optimized)
        matched = before["actions"] == after["actions"]
        assert matched, f"Mismatch in {fname}"

        lines.extend([
            f"\nTEST FILE: {fname}",
            f"Sensors: {sensors}",
            f"Target instructions: {len(original)}",
            f"Optimized instructions: {len(optimized)}",
            f"Before: {before}",
            f"After:  {after}",
            f"Pump logs match: {matched}",
        ])

    report = "\n".join(lines) + "\n"
    out_path = os.path.join(tests_dir, "test_results.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(report)

    print(report)
    print(f"Saved test results to {out_path}")

if __name__ == "__main__":
    main()
