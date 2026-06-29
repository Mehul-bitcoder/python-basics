# Python Quick Reference Guide 🐍

> Your rapid refresher for Python concepts

---

## ⭐ MOST IMPORTANT CONCEPTS (Master These First!)

1. **Mutable vs Immutable** - Understanding when objects change
2. **List/Dict/String operations** - Daily bread and butter
3. **Generators vs Lists** - Memory efficiency
4. **Decorators** - Pattern used everywhere (Flask, FastAPI, testing)
5. **OOP: `__init__`, `@property`, inheritance** - Object modeling
6. **Exception handling** - Proper `try/except/finally`
7. **Async/await** - Modern Python (web scraping, APIs)
8. **Type hints** - Code clarity and IDE support
9. **Dunder methods** - Make classes Pythonic
10. **Virtual environments** - Isolate dependencies (mandatory!)

---

## 📦 02. Data Types
- **Basics**: `str`, `int`, `float`, `bool`, `list`, `tuple`, `dict`, `set`
- **Lists**: Mutable, ordered → `[1, 2, 3]`
- **Tuples**: Immutable, ordered → `(1, 2, 3)` (faster, hashable)
- **Dicts**: Key-value pairs → `{"key": "value"}`
- **Sets**: Unique, unordered → `{1, 2, 3}`

### ⚠️ Mutable vs Immutable (CRITICAL!)
- **Mutable** (can change): `list`, `dict`, `set`
- **Immutable** (cannot change): `int`, `str`, `tuple`, `frozenset`
- **Why it matters**: Immutable objects are hashable (can be dict keys)

### List Slicing
```python
lst = [0, 1, 2, 3, 4, 5]
lst[1:4]      # [1, 2, 3] (start:stop)
lst[:3]       # [0, 1, 2] (first 3)
lst[3:]       # [3, 4, 5] (from index 3)
lst[-2:]      # [4, 5] (last 2)
lst[::2]      # [0, 2, 4] (step by 2)
lst[::-1]     # [5, 4, 3, 2, 1, 0] (reverse!)
```

### Dictionary Methods (Essential!)
```python
d = {"a": 1, "b": 2}
d.get("c", 0)           # 0 (default if key missing)
d.setdefault("c", 3)    # Sets and returns 3 if "c" not in d
d.pop("a")              # Remove and return value
d.update({"c": 3})      # Merge dicts
list(d.keys())          # ["a", "b"]
list(d.values())        # [1, 2]
list(d.items())         # [("a", 1), ("b", 2)]
```

### String Methods (Common)
```python
s = "  hello world  "
s.strip()               # "hello world" (remove whitespace)
s.split()               # ["hello", "world"]
"-".join(["a", "b"])    # "a-b"
s.replace("hello", "hi")  # "  hi world  "
s.upper() / s.lower()   # "HELLO WORLD" / "hello world"
s.startswith("he")      # True
"2" in s                # False
```

---

## ⚖️ 03. Conditionals
```python
if condition:
    # do something
elif another_condition:
    # do another thing
else:
    # fallback
```
- **Ternary**: `result = "yes" if condition else "no"`

---

## 🔁 04. Loops
```python
# For loop
for item in iterable:
    print(item)

# While loop
while condition:
    # do something

# For-else (runs if no break)
for item in items:
    if found:
        break
else:
    print("Not found")

# Walrus operator := (assign + use)
while (line := file.readline()):
    print(line)
```

### Loop Control
- **`break`**: Exit loop immediately
- **`continue`**: Skip to next iteration
- **`pass`**: Do nothing (placeholder)

---

## 🔧 Built-in Functions (Must Know!)
```python
# Transformations
map(func, iterable)           # Apply func to each item
filter(func, iterable)        # Keep items where func returns True
sorted(iterable)              # Return sorted list
reversed(iterable)            # Return reversed iterator
sum([1, 2, 3])                # 6
len([1, 2, 3])                # 3

# Boolean checks
any([False, True, False])     # True (at least one True)
all([True, True, False])      # False (all must be True)

# Iteration
range(5)                      # 0, 1, 2, 3, 4
enumerate(lst)                # (index, value) pairs
zip(list1, list2)             # Pair elements from multiple lists

# Type conversions
int("10"), float("10.5"), str(10), list("abc"), dict([("a", 1)])
```

---

## 🎯 05. Functions
```python
def function_name(param1, param2="default"):
    """Docstring"""
    return result

# Lambda
square = lambda x: x ** 2

# *args, **kwargs
def flexible(*args, **kwargs):
    pass
```
- **Scopes**: LEGB → Local, Enclosing, Global, Built-in
- **`nonlocal`**: Modify enclosing scope variable
- **`global`**: Modify global scope variable

### Type Hints (Modern Python!)
```python
def greet(name: str, age: int = 25) -> str:
    return f"Hello {name}"

from typing import List, Dict, Optional, Union, Any

def process(items: List[str]) -> Dict[str, int]:
    return {item: len(item) for item in items}

# Optional = can be None
def find(key: str) -> Optional[int]:
    return None

# Union = multiple types
def parse(val: Union[int, str]) -> int:
    return int(val)
```

---

## 📦 Modules & Imports
```python
# Basic import
import math
math.sqrt(16)

# Import specific
from math import sqrt, pi

# Import all (avoid!)
from math import *

# Alias
import numpy as np

# Relative imports (in packages)
from .module import func      # Same directory
from ..module import func     # Parent directory
```

### Main Guard (Important!)
```python
if __name__ == "__main__":
    # Only runs if script is executed directly
    # Not when imported as a module
    main()
```

---

## 📋 07. Comprehensions
```python
# List comprehension
squares = [x**2 for x in range(10) if x % 2 == 0]

# Dict comprehension
{k: v for k, v in items.items() if condition}

# Set comprehension
{x for x in items if condition}

# Generator expression (lazy)
(x**2 for x in range(10))  # Returns generator object
```

---

## ⚡ 08. Generators
```python
def simple_gen():
    yield 1
    yield 2
    yield 3

gen = simple_gen()
next(gen)  # 1
next(gen)  # 2
```
- **Why?** Memory efficient (lazy evaluation)
- **Infinite generators**: `while True: yield value`
- **`.send()`**: Send values into generator
- **`.close()`**: Stop generator manually

---

## 🎨 09. Decorators
```python
from functools import wraps

def my_decorator(func):
    @wraps(func)  # Preserves original function metadata
    def wrapper(*args, **kwargs):
        # Before
        result = func(*args, **kwargs)
        # After
        return result
    return wrapper

@my_decorator
def my_function():
    pass
```
- **Use cases**: Logging, authentication, timing, caching
- **Stacking**: Multiple decorators stack bottom-up

---

## 🏗️ 10. OOP
```python
class MyClass:
    class_var = "shared"  # Class variable
    
    def __init__(self, value):
        self.instance_var = value  # Instance variable
    
    def method(self):
        return self.instance_var
    
    @staticmethod
    def static_method():
        pass  # No self, no cls
    
    @classmethod
    def class_method(cls):
        return cls.class_var
    
    @property
    def computed(self):
        return self.instance_var * 2
```

### Dunder/Magic Methods (⭐ Important!)
```python
class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    
    def __str__(self):
        # str() or print() → human-readable
        return f"{self.name}: ${self.price}"
    
    def __repr__(self):
        # repr() → developer-friendly, unambiguous
        return f"Item('{self.name}', {self.price})"
    
    def __len__(self):
        return len(self.name)
    
    def __eq__(self, other):
        # == comparison
        return self.price == other.price
    
    def __lt__(self, other):
        # < comparison (also enables sorting)
        return self.price < other.price
    
    def __add__(self, other):
        # + operator
        return self.price + other.price
    
    def __getitem__(self, key):
        # obj[key] access
        return getattr(self, key)
    
    def __call__(self):
        # obj() - makes instance callable
        return f"Calling {self.name}"
```

### Inheritance
```python
class Parent:
    pass

class Child(Parent):
    def __init__(self):
        super().__init__()  # Call parent's __init__
```
- **MRO (Method Resolution Order)**: `ClassName.__mro__` or `.mro()`
- **Multiple inheritance**: Left-to-right, depth-first

### Iterators & Iterables (⭐ Critical Concept!)
```python
# Iterable: Has __iter__() → returns iterator
# Iterator: Has __next__() → returns next item

class Countdown:
    def __init__(self, start):
        self.current = start
    
    def __iter__(self):
        return self  # Makes it iterable
    
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

# Use it
for num in Countdown(3):  # 3, 2, 1
    print(num)
```

---

## ❌ 11. Exceptions
```python
try:
    risky_operation()
except SpecificError as e:
    handle_error(e)
except (Error1, Error2):
    handle_multiple()
except Exception as e:
    catch_all(e)
else:
    # Runs if no exception
    pass
finally:
    # Always runs
    cleanup()

# Raising
raise ValueError("Custom message")

# Custom exceptions
class MyError(Exception):
    pass
```

---

## 🧵 12. Threading & Concurrency
```python
import threading

def worker():
    print("Working...")

thread = threading.Thread(target=worker)
thread.start()
thread.join()  # Wait for completion

# Lock (prevent race conditions)
lock = threading.Lock()
with lock:
    # Critical section
    pass
```

### Multiprocessing
```python
from multiprocessing import Process, Queue, Value

p = Process(target=worker)
p.start()
p.join()
```
- **GIL (Global Interpreter Lock)**: Threads don't run Python in parallel (use multiprocessing for CPU-bound)
- **Threading**: Good for I/O-bound (network, files)
- **Multiprocessing**: Good for CPU-bound (calculations)

---

## ⚙️ 13. Async Python
```python
import asyncio

async def async_function():
    await asyncio.sleep(1)  # Non-blocking wait
    return "Done"

# Run
asyncio.run(async_function())

# Multiple tasks
async def main():
    task1 = asyncio.create_task(async_function())
    task2 = asyncio.create_task(async_function())
    await task1
    await task2

# Gather (run concurrently)
await asyncio.gather(task1, task2)
```
- **Key**: `async def` + `await`
- **Event loop**: Manages async tasks
- **Best for**: I/O-bound operations (web requests, file I/O)

---

## ✅ 14. Pydantic
```python
from pydantic import BaseModel, Field

class User(BaseModel):
    id: int
    name: str
    email: str = Field(..., pattern=r'.+@.+\..+')
    age: int = Field(ge=0, le=120)

# Auto-validation
user = User(**data)  # Raises ValidationError if invalid
user.id  # Access fields
user.model_dump()  # Convert to dict
```
- **Purpose**: Data validation + type checking
- **`**dict`**: Unpacks dict into keyword args
- **Field**: Add constraints, defaults, descriptions
- **Optional**: `from typing import Optional` → `Optional[str] = None`

---

## 🔑 Quick Tips

### Virtual Environments (⭐ CRITICAL for Every Project!)
```bash
# Create venv
python -m venv .venv

# Activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# Windows CMD: .\.venv\Scripts\activate.bat
# Mac/Linux: source .venv/bin/activate

# Install packages
pip install package_name
pip install -r requirements.txt

# Save dependencies
pip freeze > requirements.txt

# Deactivate
deactivate
```
**Why?**: Isolates project dependencies, prevents conflicts

### File Handling
```python
# Read
with open('file.txt', 'r') as f:
    content = f.read()           # Entire file
    lines = f.readlines()        # List of lines
    for line in f:               # Memory efficient
        print(line.strip())

# Write
with open('file.txt', 'w') as f:  # 'w' overwrites
    f.write("Hello\n")

# Append
with open('file.txt', 'a') as f:  # 'a' appends
    f.write("More\n")

# Read & write
with open('file.txt', 'r+') as f:
    content = f.read()
    f.write("\nNew line")
```
**Modes**: `r` (read), `w` (write), `a` (append), `b` (binary), `+` (read+write)

### Unpacking
```python
# List/Tuple unpacking
a, b, c = [1, 2, 3]
first, *rest, last = [1, 2, 3, 4, 5]  # rest = [2, 3, 4]

# Dict unpacking
*args   # Positional: [1, 2, 3] → func(1, 2, 3)
**kwargs  # Keyword: {"a": 1} → func(a=1)

# Swap
a, b = b, a
```

### F-strings (⭐ Use These!)
```python
name = "Alice"
age = 30
f"Hello {name}"                    # Hello Alice
f"{age} years old"                 # 30 years old
f"{name.upper()}"                  # ALICE
f"{2 + 2}"                         # 4
f"{value:.2f}"                     # 2 decimal places
f"{value:10}"                      # Pad to width 10
f"{value:>10}"                     # Right-align
f"{1000000:,}"                     # 1,000,000
```

### Enumerate & Zip
```python
for i, item in enumerate(items):
    print(i, item)

for a, b in zip(list1, list2):
    print(a, b)
```

### Context Managers
```python
with open('file.txt') as f:
    data = f.read()  # Auto-closes file

# Multiple contexts
with open('in.txt') as f_in, open('out.txt', 'w') as f_out:
    f_out.write(f_in.read())
```

### Assert (Testing/Debugging)
```python
assert condition, "Error message"
assert x > 0, "x must be positive"
# Raises AssertionError if False
```

### List vs Generator Performance
```python
# List - all in memory at once
numbers = [x**2 for x in range(1000000)]  # Uses ~40MB

# Generator - lazy, one at a time
numbers = (x**2 for x in range(1000000))  # Uses ~100 bytes!

# Use generators for:
# - Large data sets
# - Streaming data
# - Pipelines
```

---

## ⚠️ Python Gotchas (Common Mistakes!)

### 1. Mutable Default Arguments
```python
# ❌ WRONG - list is shared across calls!
def add_item(item, lst=[]):
    lst.append(item)
    return lst

add_item(1)  # [1]
add_item(2)  # [1, 2] - Unexpected!

# ✅ CORRECT
def add_item(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst
```

### 2. Late Binding Closures
```python
# ❌ WRONG - all functions use final value of i
funcs = [lambda: i for i in range(3)]
[f() for f in funcs]  # [2, 2, 2] - All return 2!

# ✅ CORRECT
funcs = [lambda i=i: i for i in range(3)]
[f() for f in funcs]  # [0, 1, 2]
```

### 3. Modifying List While Iterating
```python
# ❌ WRONG
items = [1, 2, 3, 4]
for item in items:
    if item % 2 == 0:
        items.remove(item)  # Skips elements!

# ✅ CORRECT - iterate over copy
for item in items[:]:
    if item % 2 == 0:
        items.remove(item)

# ✅ BETTER - list comprehension
items = [x for x in items if x % 2 != 0]
```

### 4. `is` vs `==`
```python
a = [1, 2, 3]
b = [1, 2, 3]
a == b  # True (same values)
a is b  # False (different objects)

# Use 'is' ONLY for None, True, False
if x is None:  # ✅ Correct
if x == None:  # ❌ Use 'is' instead
```

### 5. Integer Division
```python
# Python 3
5 / 2   # 2.5 (float division)
5 // 2  # 2 (integer/floor division)
```

### 6. Dictionary Iteration Order
```python
# Python 3.7+: Dicts maintain insertion order
# Before 3.7: Order was NOT guaranteed!
```

---

## 📚 Learning Path Priority
1. ✅ **Comprehensions** (07) - Daily use
2. ✅ **Generators** (08) - Memory efficiency
3. ✅ **Decorators** (09) - Pattern everywhere
4. ✅ **OOP** (10) - Classes, inheritance, properties
5. ✅ **Exceptions** (11) - Error handling
6. ✅ **Async** (13) - Modern Python
7. ✅ **Pydantic** (14) - Data validation (FastAPI uses this!)
8. ⚡ **Threading** (12) - Advanced (skip if rushed)

---

## 🎯 Test Yourself
- Can you write a generator that yields Fibonacci numbers?
- Create a decorator that times function execution
- Build a class with `@property`, `@classmethod`, and inheritance
- Handle file operations with proper exception handling
- Use `asyncio.gather()` to run 3 tasks concurrently
- Validate a nested Pydantic model
- Explain difference between `is` and `==`
- Write a class with `__str__`, `__repr__`, and `__eq__`
- Use type hints with Optional, Union, and List
- Create a context manager using `with` statement

---

## 📚 Essential Standard Library Modules

### collections
```python
from collections import Counter, defaultdict, namedtuple, deque

# Counter - count occurrences
Counter(['a', 'b', 'a', 'c', 'b', 'a'])  # {'a': 3, 'b': 2, 'c': 1}

# defaultdict - auto-initialize missing keys
d = defaultdict(list)
d['key'].append(1)  # No KeyError!

# namedtuple - lightweight class
Point = namedtuple('Point', ['x', 'y'])
p = Point(1, 2)
p.x  # 1

# deque - fast append/pop from both ends
d = deque([1, 2, 3])
d.appendleft(0)  # [0, 1, 2, 3]
```

### itertools (Power Tools!)
```python
from itertools import chain, cycle, islice, combinations, permutations

chain([1, 2], [3, 4])         # 1, 2, 3, 4 (flatten)
cycle([1, 2])                  # 1, 2, 1, 2, 1, 2... (infinite)
islice(range(10), 2, 5)       # 2, 3, 4 (slice iterator)
combinations([1, 2, 3], 2)    # (1,2), (1,3), (2,3)
permutations([1, 2, 3], 2)    # (1,2), (1,3), (2,1), (2,3), (3,1), (3,2)
```

### datetime
```python
from datetime import datetime, timedelta

now = datetime.now()
now.strftime("%Y-%m-%d %H:%M:%S")  # "2026-02-08 14:30:00"
datetime.strptime("2026-02-08", "%Y-%m-%d")

# Arithmetic
tomorrow = now + timedelta(days=1)
```

### pathlib (Modern File Paths!)
```python
from pathlib import Path

p = Path("folder/file.txt")
p.exists()           # True/False
p.read_text()        # Read file
p.write_text("hi")   # Write file
p.parent             # Path("folder")
p.name               # "file.txt"
p.stem               # "file"
p.suffix             # ".txt"

# Iterate files
for file in Path(".").glob("*.py"):
    print(file)
```

### json
```python
import json

# Serialize
json.dumps({"key": "value"})           # To string
json.dump(data, file)                  # To file

# Deserialize
json.loads('{"key": "value"}')         # From string
json.load(file)                        # From file
```

### re (Regular Expressions)
```python
import re

re.match(r'\d+', '123abc')        # Match at start
re.search(r'\d+', 'abc123')       # Search anywhere
re.findall(r'\d+', 'a1b2c3')      # ['1', '2', '3']
re.sub(r'\d+', 'X', 'a1b2')       # 'aXbX' (replace)
```

---

## 🎓 Best Practices Summary

1. **Use virtual environments** for every project
2. **Type hints** for functions and variables
3. **List comprehensions** over loops when readable
4. **Generators** for large datasets
5. **Context managers** (`with`) for resources
6. **F-strings** for string formatting
7. **pathlib** instead of `os.path`
8. **Specific exceptions** over bare `except:`
9. **`if __name__ == "__main__"`** for script entry point
10. **PEP 8** - Python style guide (use `black` formatter!)

---

**Next Steps**: Run each folder's code, modify one thing per file, move on!
