#!/usr/bin/env python3
"""Standalone checker for the Brainfuck constant claim (n = 183).

Written directly from the definitions in the bank entry for
brainfuck-constants-shorter and the esolangs "Brainfuck constants" page:

- unbounded right tape, all cells start at 0, pointer starts at cell 0
- strict 8-bit non-wrapping semantics: a '+' that would exceed 255 or a '-'
  that would go below 0 is a failure (the program must not rely on wrapping)
- the pointer must never move left of cell 0
- the program must halt (step limit 10^7) with the pointer on a cell
  holding exactly the target value

Usage: python3 checker.py <program.bf> <n>
Prints one line starting with PASS or FAIL and exits 0 on PASS, 1 on FAIL.
Standard library only.
"""
import sys

STEP_LIMIT = 10_000_000


def main() -> int:
    if len(sys.argv) != 3:
        print("FAIL usage: checker.py <program.bf> <n>")
        return 1
    path, target = sys.argv[1], int(sys.argv[2])
    with open(path, "r", encoding="utf-8") as f:
        raw = f.read()
    code = [c for c in raw if c in "+-<>[]"]
    if any(c not in "+-<>[] \t\r\n" for c in raw):
        print("FAIL program file contains non-Brainfuck characters")
        return 1

    jump = {}
    stack = []
    for i, c in enumerate(code):
        if c == "[":
            stack.append(i)
        elif c == "]":
            if not stack:
                print("FAIL unmatched ]")
                return 1
            j = stack.pop()
            jump[i] = j
            jump[j] = i
    if stack:
        print("FAIL unmatched [")
        return 1

    tape = {}
    ptr = 0
    min_ptr = 0
    max_ptr = 0
    min_cell = 0
    max_cell = 0
    steps = 0
    pc = 0
    while pc < len(code):
        if steps >= STEP_LIMIT:
            print(f"FAIL did not halt within {STEP_LIMIT} steps")
            return 1
        c = code[pc]
        steps += 1
        if c == "+":
            v = tape.get(ptr, 0) + 1
            if v > 255:
                print(f"FAIL overflow at step {steps}: cell {ptr} would exceed 255 (wrapping relied on)")
                return 1
            tape[ptr] = v
            max_cell = max(max_cell, v)
        elif c == "-":
            v = tape.get(ptr, 0) - 1
            if v < 0:
                print(f"FAIL underflow at step {steps}: cell {ptr} would go below 0 (wrapping relied on)")
                return 1
            tape[ptr] = v
            min_cell = min(min_cell, v)
        elif c == ">":
            ptr += 1
            max_ptr = max(max_ptr, ptr)
        elif c == "<":
            ptr -= 1
            min_ptr = min(min_ptr, ptr)
            if ptr < 0:
                print(f"FAIL pointer moved left of cell 0 at step {steps}")
                return 1
        elif c == "[":
            if tape.get(ptr, 0) == 0:
                pc = jump[pc]
        elif c == "]":
            if tape.get(ptr, 0) != 0:
                pc = jump[pc]
        pc += 1

    value = tape.get(ptr, 0)
    if value != target:
        print(f"FAIL final pointer cell holds {value}, expected {target}")
        return 1
    print(
        f"PASS len={len(code)} value={value} steps={steps} ptr={ptr} "
        f"minptr={min_ptr} maxptr={max_ptr} mincell={min_cell} maxcell={max_cell}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
