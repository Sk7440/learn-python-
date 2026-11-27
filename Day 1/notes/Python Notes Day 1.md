# Python notes, day 1

Your five notebook pages, written out neatly in order, with mistakes fixed and a few gaps filled in.

- Blue pen: your notes
- Red pen: correction
- Green pen: added

[How Python runs](#language) [Variables & data types](#variables) [Strings](#strings) [Type conversion](#conversion) [Input, output & f-strings](#io)

DATE: **28/11/26**DAY: **Saturday**

## Python

### Types of language

Compiled language

Interpreted language

→ ~~Reads code line by line~~ Reads the whole program at once

→ Reads code line by line

→ Converts all the code into machine code (a separate file)

→ Converts one line at a time

→ Executes all the code at the same time, after translating

→ Executes code line by line, stops at the first error

→ e.g. C, C++

→ e.g. Python, JavaScript

**Fix:** your note had "line by line" in both columns. The real difference is that a compiler translates the whole program first, while an interpreter goes one line at a time.

Python is an interpreted language. Execution is done by the Python Virtual Machine (PVM).

\+ Behind the scenes, Python first turns your code into bytecode, then the PVM runs that bytecode.

### Setup

- Installation of Python ✓
- Installation of VS Code ✓
- Download extensions: Python, Code Runner ✓

### Comments

Comments are lines that the Python interpreter ignores. They are notes for us, not for Python.

#### Single-line comment → use \#

```
# this is a comment
print("Hello")   # a comment after code
```

#### Multi-line comment → use a doc-string (triple quotes)

```
"""
Hello, this is a
multi-line comment
"""
```

\+ Strictly, """...""" is a string, not a true comment. Python only skips it because it isn't stored anywhere. That's why your note says "this is not a comment".

page 1

DATE: **28/11/26**DAY: **Saturday**

## Variables

Variables are used as storage to store things in Python, so we can use them later.

```
name = "Sultan"
score = 95
```

### Rules

- Cannot start a variable name with a number → 1name ✗ name1 ✓
- Cannot use spaces → my name ✗ my_name ✓
- Cannot use special characters (@ $ - !) → only underscore \_ is allowed
- Cannot use Python keywords → if, for, class, True
- Names are case-sensitive → Name and name are two different variables

**Fix:** numbers are allowed in a name, just not as the first character.

### Naming conventions

- camelCase → myName
- PascalCase → MyName (Python uses this for class names)
- snake_case → my_name (Python's standard style for variables)

Variables store data types.

### Data types

3 types to learn: **Numbers**, **String**, **Boolean**

#### 1. Numbers

- Integer (int) → 10, -3 (whole numbers)
- Float → 3.14, 2.0 (decimal numbers)
- Complex → 2 + 3j

#### 2. String

~~Used to store anything in Python~~ Stores text, written inside quotes → "Sultan", 'hello'

**Fix:** "25" in quotes is text, not a number. You can't do maths with it until you convert it.

#### 3. Boolean

Gives the result True or False (capital T and F)

5 > 3→ True

page 2

DATE: **28/11/26**DAY: **Saturday**

## How strings work

A string is a sequence of characters. Every character sits at its own position, called an index.

String takes more space than other data types. More precisely: a string's memory grows with its length, since every character takes space.

### String indexing

```
name = "SULTAN"
```

letterSULTAN positive012345 negative-6-5-4-3-2-1

- **Positive indexing** starts at 0 from the left
- **Negative indexing** starts at -1 from the right

name\[0\]→ 'S' name\[3\]→ 'T' name\[-1\]→ 'N' name\[-6\]→ 'S'

### String slicing

Cutting out (separating) a part of a string is called string slicing.

\[ start : stop : step \]

- start → where to begin (included)
- stop → where to end (NOT included)
- step → how many to jump (default is 1)

name\[0:3\]→ 'SUL' name\[2:\]→ 'LTAN' name\[:4\]→ 'SULT' name\[::2\]→ 'SLA' name\[::-1\]→ 'NATLUS' (reversed)

\+ name\[0:3\] stops before index 3, so 'T' is not included.

page 3

DATE: **28/11/26**DAY: **Saturday**

## Type conversion

Implicit

Explicit

Python automatically converts data from one type to another

We convert it ourselves using int(), float(), bool(), str()

5 + 2.5 → 7.5 (int becomes float)

int("25") → 25

**Fix:** the function is **bool()**, not boolean().

int("25")→ 25 float(5)→ 5.0 str(10)→ "10" bool(0)→ False int("hello")→ error (ValueError)

### Falsy values in Python

These values count as False:

- 0 → zero
- False
- "" → empty string
- \[ \] → empty list
- ( ) → empty tuple
- { } → empty dictionary
- None, 0.0 and set() (empty set)

\+ Everything else is truthy:

bool("hi")→ True bool(\[1, 2\])→ True bool(" ")→ True (a space is not empty)

page 4

DATE: **28/11/26**DAY: **Saturday**

## Input and output

- print() → shows output
- input() → takes input from the user

\+ input() always gives back a string, so convert it before doing maths:

```
age = int(input("Enter your age: "))
print(age + 1)
```

### Formatted string (f-string)

Put **f** before the quotes and put variables inside **{ }**

```
name = "Sultan"
print(f"My name is {name}")
```

output→ My name is Sultan

**Fix:** f"My name is Sultan" runs, but the f only does something when a variable goes inside { }.

### Raw string

Put **r** before the quotes → the backslash \\ is treated as a normal character (no escape codes like \\n)

print("C:\\new")→ C: and "ew" on a new line, because \\n means new line print(r"C:\\new")→ C:\\new

\+ Useful for Windows file paths.

page 5