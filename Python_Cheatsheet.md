# Python Cheatsheet
Short reminders with runnable examples.

Else, a good documentation site:
 - a) https://pythoncheatsheet.org
 - <b) https://devdocs.io

---

## 1. Basics

```python
# Comment
x = 5               # no declaration keyword, no type needed
x = "now a string"  # variables can change type
name, age = "Ana", 30   # multiple assignment
a, b = b, a             # swap values

print("Hello", name)          # Hello Ana
print(f"{name} is {age}")     # f-string: the modern way to format text
print(f"{3.14159:.2f}")       # 3.14 (2 decimal places)

answer = input("Your name? ")  # always returns a str
n = int(input("A number? "))   # convert it yourself
```

Indentation (4 spaces) defines blocks.

---

## 2. Data types

| Type    | Example                  | Mutable? | Notes                         |
|---------|--------------------------|----------|-------------------------------|
| `int`   | `42`                     | –        | no size limit                 |
| `float` | `3.14`                   | –        |                               |
| `bool`  | `True`, `False`          | –        | capitalized!                  |
| `str`   | `"hi"` or `'hi'`         | no       |                               |
| `None`  | `None`                   | –        | "nothing", like null          |
| `list`  | `[1, 2, 3]`              | yes      | ordered, the workhorse        |
| `tuple` | `(1, 2, 3)`              | no       | fixed list                    |
| `dict`  | `{"a": 1, "b": 2}`       | yes      | key → value                   |
| `set`   | `{1, 2, 3}`              | yes      | unique items, no order        |

```python
type(42)          # <class 'int'>
int("5")          # 5
str(5)            # "5"
float("2.5")      # 2.5
list("abc")       # ['a', 'b', 'c']
```

### Operators
```python
7 / 2     # 3.5   (always a float)
7 // 2    # 3     (integer division)
7 % 2     # 1     (remainder)
2 ** 3    # 8     (power)

==  !=  <  >  <=  >=        # comparisons
and  or  not                # logic (words, not && || !)
in   not in                 # membership: "a" in "cat" → True
is   is not                 # identity: use with None → x is None
```

### Strings
```python
s = "Hello World"
len(s)            # 11
s[0]              # 'H'
s[-1]             # 'd'  (negative = from the end)
s[0:5]            # 'Hello'  (slice: start included, end excluded)
s[::-1]           # reversed
s.lower(), s.upper()
s.split(" ")      # ['Hello', 'World']
"-".join(["a", "b"])  # 'a-b'
s.replace("World", "Py")
s.strip()         # remove surrounding whitespace
s.startswith("He")
"""multi
line string"""
```

### Lists
```python
nums = [3, 1, 2]
nums.append(4)        # [3, 1, 2, 4]
nums.insert(0, 9)     # insert at index
nums.remove(1)        # remove by value
nums.pop()            # remove + return last
nums.sort()           # sorts in place
sorted(nums)          # returns a new sorted list
len(nums), sum(nums), min(nums), max(nums)
nums[1:3]             # slicing works like strings
nums + [5, 6]         # concatenation
```

### Dicts
```python
person = {"name": "Ana", "age": 30}
person["name"]               # 'Ana'  (KeyError if missing)
person.get("city", "?")      # '?'    (safe access with default)
person["city"] = "Bern"      # add / update
del person["age"]
"name" in person             # True (checks keys)
person.keys(), person.values(), person.items()
```

### Sets
```python
s = {1, 2, 3}
s.add(4)
{1, 2} | {2, 3}   # union        {1, 2, 3}
{1, 2} & {2, 3}   # intersection {2}
set([1, 1, 2])    # remove duplicates → {1, 2}
```

---

## 3. Conditions

```python
if age >= 18:
    print("adult")
elif age >= 13:
    print("teen")
else:
    print("child")

# one-liner (ternary)
status = "adult" if age >= 18 else "minor"

# "truthy" / "falsy": 0, "", [], {}, None are False
if my_list:          # True if the list is not empty
    ...

# match (Python 3.10+), like switch
match command:
    case "start":
        print("go")
    case "stop" | "quit":
        print("bye")
    case _:
        print("unknown")
```

---

## 4. Loops

```python
# for: loops over any collection
for fruit in ["apple", "pear"]:
    print(fruit)

for i in range(5):          # 0,1,2,3,4
    ...
for i in range(2, 10, 2):   # 2,4,6,8  (start, stop, step)
    ...

# need the index too? use enumerate
for i, fruit in enumerate(["apple", "pear"]):
    print(i, fruit)

# two lists side by side
for name, age in zip(["Ana", "Bo"], [30, 25]):
    ...

# dict loop
for key, value in person.items():
    print(key, value)

# while
count = 0
while count < 3:
    count += 1          # no ++ in Python

break       # exit the loop
continue    # skip to next iteration
```

### Comprehensions: build a list in one line
```python
squares = [x**2 for x in range(5)]            # [0, 1, 4, 9, 16]
evens   = [x for x in range(10) if x % 2 == 0]
lengths = {w: len(w) for w in ["hi", "hello"]}  # dict comprehension
```

---

## 5. Functions

```python
def greet(name, greeting="Hello"):   # default argument
    """Docstring: describes the function."""
    return f"{greeting}, {name}!"

greet("Ana")                    # 'Hello, Ana!'
greet("Ana", greeting="Hi")     # keyword argument

# with type hints (optional, but good practice)
def add(a: int, b: int) -> int:
    return a + b

# return several values (actually returns a tuple)
def min_max(nums):
    return min(nums), max(nums)
lo, hi = min_max([3, 1, 2])

# any number of arguments
def total(*args, **kwargs):
    print(args)     # tuple of positional args
    print(kwargs)   # dict of keyword args

# lambda: tiny anonymous function
square = lambda x: x * x
sorted(["bob", "Al"], key=lambda s: s.lower())
```

A function without `return` returns `None`.

---

## 6. Modules & imports

```python
import math
math.sqrt(16)

from math import sqrt, pi
sqrt(16)

import numpy as np          # alias (needs: uv add numpy)

from random import randint
randint(1, 6)
```

**Your own module.** A `.py` file is a module:
```
project/
├── helpers.py     ← def say_hi(): ...
└── main.py
```
```python
# main.py
from helpers import say_hi
say_hi()
```

**Run code only when the file is executed directly** (not when it's imported):
```python
def main():
    print("running")

if __name__ == "__main__":
    main()
```

Useful built-in modules: `math`, `random`, `datetime`, `pathlib`, `json`, `csv`, `os`, `time`.

---

## 7. Errors

```python
try:
    n = int("abc")
except ValueError as e:
    print("Not a number:", e)
else:
    print("ran only if no error")
finally:
    print("always runs")

raise ValueError("custom message")   # throw your own error
```

Common ones: `NameError` (typo/undefined variable), `TypeError` (wrong type, e.g. `"a" + 1`), `IndexError`, `KeyError`, `IndentationError`.

---

## 8. Files

```python
# "with" closes the file automatically
with open("notes.txt", "w") as f:    # "w" write, "a" append, "r" read
    f.write("Hello\n")

with open("notes.txt") as f:
    for line in f:
        print(line.strip())

# modern path handling
from pathlib import Path
Path("notes.txt").read_text()
```

---

## 9. Classes (the basics)

```python
class Dog:
    def __init__(self, name):     # constructor
        self.name = name          # attribute

    def bark(self):               # method: always takes self first
        return f"{self.name} says woof"

rex = Dog("Rex")
rex.bark()          # 'Rex says woof'
```

---

## 10. Handy built-ins

```python
len()  range()  print()  input()  type()  isinstance(x, int)
sum()  min()  max()  abs()  round(3.567, 1)
sorted()  reversed()  enumerate()  zip()
any([False, True])  all([True, True])
help(str)   dir(str)     # explore anything from the REPL
```

---

## 11. Gotchas (things that trip people up)

- `=` assigns, `==` compares.
- `True` / `False` / `None` are capitalized.
- `input()` always returns a string, so convert it with `int()`.
- `range(5)` stops at **4**.
- Lists are copied by reference: `b = a` means **the same list**. Use `b = a.copy()` for a real copy.
- Don't use a mutable default argument: write `def f(x=None)`, not `def f(x=[])`.
- Mixing tabs and spaces breaks indentation. Let VS Code / Ruff handle it.

---

## 12. uv workflow reminder

```sh
uv init my-project      # new project
uv add requests         # add a library
uv run main.py          # run with the project's environment
uv run python           # interactive REPL
```
