# PY-001 — How Python actually runs (my notes)

Date: 2026-12-14 | Status: IN_PROGRESS | Track: PYTHON

## The one-line version

CPU only understands **machine code**. Your `.py` file is not machine code.
`python3` is a program that reads your file and presses CPU buttons for you.

## The three "languages"

| Thing | What it is | Who reads it |
|---|---|---|
| Source (`.py`) | Text you write | Humans + the compiler |
| Bytecode (`.pyc`) | Simple numbered command list (LOAD, CALL, +) | The PVM only — CPU can't |
| Machine code | Real CPU instructions (x86-64) | The CPU hardware directly |

- Machine code = actual button presses on the machine. CPU-specific.
- Bytecode = portable "intent" — same on any computer. Useless without
  an interpreter.
- `.pyc` files are just a CACHE. Only **imported** modules get cached —
  a script you run directly is compiled in memory every time.

## The flow — who does what

```
YOU write      →  source (.py text)
COMPILER       →  text → bytecode (numbers in memory)     [inside python3]
PVM            →  walks the list, presses matching buttons [inside python3]
MACHINE CODE   →  the buttons — C functions already inside  [inside python3]
CPU            →  runs python3's machine code; NEVER sees
                  your .py or bytecode
```

Key: `python3` is ONE program doing all three jobs — it contains the
compiler, the PVM loop, AND all the machine-code functions.

## What the PVM does (the interpreter)

A dumb patient loop, 4 steps forever:

```
1. READ    → next command number (e.g. LOAD_NAME)
2. LOOK UP → which C function handles that number
3. RUN     → that machine code does the real work
4. MOVE    → advance to next command → repeat
```

It also keeps a **value stack** (scratchpad) where each command leaves
things for the next. Example `print("hi")`:

```
LOAD_NAME print   → stack: [print]
LOAD_CONST 'hi'   → stack: [print, "hi"]
CALL_FUNCTION 1   → pop both, run print → "hi" on screen
POP_TOP           → discard result
RETURN_VALUE      → done
```

## The biggest misconception (fixed)

**Bytecode is NEVER converted to machine code.** Nobody translates it.
The machine code for every operation already exists inside the ~30MB
`python3` binary. Each bytecode command is just a NUMBER that looks up
which pre-existing machine-code function runs next.

- Bytecode command = a table row number
- Table lives inside python3 = number → address of a C function
- PVM action = look up number → jump to that function → CPU runs it

Analogy: vending machine button `B7`. Nothing converts "B7" into a
snack — the dispensing machinery already exists; B7 just selects it.

## Who made the machine code in python3?

A **C compiler** (gcc/clang) translated CPython's C source into machine
code once, long ago — that's the binary you installed. So the real
chain: C source → machine code (once, at build time). Python source →
bytecode → selects existing machine code (every run).

## Where things live physically

- Bytecode cache: `__pycache__/name.cpython-3XX.pyc` (version-locked;
  safe to delete — regenerates)
- Machine code: inside `/path/to/python3` binary (`file $(which python3)`
  → "ELF executable")
- See the command list: `python3 -m dis yourfile.py`

## Error stages

- `SyntaxError` = compile stage → dies before ANY line runs
- `TypeError` etc. = run stage → earlier lines already executed

## Extras learned

- Python 3.11+ (PEP 659): interpreter is adaptive — hot opcodes get
  specialized to type-specific versions at runtime. PyPy is a
  different Python that DOES compile bytecode → machine code via JIT.
- CPython = the reference implementation, written in C.
