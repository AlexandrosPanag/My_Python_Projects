# Python Basics: Personal Study Notes

> **Disclaimer:** These notes are my own independent write-up, composed in my own words with my own examples while studying an introductory Python course. They are not copied from, endorsed by, or affiliated with Coursera or any course provider. The course itself can be found here: [Python for Data Science & AI: Hands-On Development](https://www.coursera.org/learn/python-for-applied-data-science-ai/home/welcome).

---

## 1. Basics

### Comments
Anything after `#` on a line is skipped by Python. Use it to explain your code.

```python
# Compute the total price
total = 3 * 4.5  # inline comment
```

### Variables
A variable is a name that points to a value. Create one with `=`.

```python
city = "Athens"
count = 10
```

### Printing
`print()` shows values in the console.

```python
print("Total:", total)
```

---

## 2. Data Types

| Type | Meaning | Example |
|---|---|---|
| `int` | Whole number | `age = 30` |
| `float` | Number with a decimal part | `price = 9.99` |
| `bool` | Truth value | `done = True` |
| `str` | Text | `word = "python"` |

Check a value's type with `type(value)`.

### Type casting
Converting a value from one type to another.

```python
int("42")     # 42
float(3)      # 3.0
str(7)        # "7"
```

---

## 3. Arithmetic Operators

```python
a, b = 17, 5

a + b    # 22    sum
a - b    # 12    difference
a * b    # 85    product
a / b    # 3.4   true division (always a float)
a // b   # 3     floor division (whole part of the quotient)
a % b    # 2     modulo (remainder)
```

---

## 4. Working with Strings

### Joining
```python
greeting = "Good " + "morning"   # "Good morning"
```

### Length
```python
len("data")   # 4
```

### Indexing
Positions start at 0. Negative numbers count from the end.

```python
s = "science"
s[0]    # "s"
s[-1]   # "e"
```

### Slicing
`s[start:stop]` takes characters from `start` up to, but not including, `stop`. An optional third value is the stride (step size).

```python
s[0:3]   # "sci"
s[3:]    # "ence"
s[::2]   # "sinc"
```

### Changing case
```python
"Mixed Case".lower()   # "mixed case"
"Mixed Case".upper()   # "MIXED CASE"
```

### Removing surrounding whitespace
```python
"  padded  ".strip()   # "padded"
```

### Replacing text
```python
"red apple".replace("red", "green")   # "green apple"
```

### Splitting into a list
With no argument, `split()` breaks on whitespace. Pass a delimiter to split on a specific character.

```python
"a,b,c".split(",")    # ["a", "b", "c"]
"hello world".split() # ["hello", "world"]
```

### Escape sequences
A backslash `\` before a character gives it special meaning.

```python
"line1\nline2"    # newline
"tab\there"       # tab
"say \"hi\""      # literal double quote
"C:\\folder"      # literal backslash
```

---

## 5. Lists

A list is an ordered, **mutable** collection written in square brackets. It can hold mixed types, including other lists and tuples.

```python
items = ["book", 4.5, 2024]
nested = ["x", 1, [10, 20], ("a", 2)]
```

### Indexing
Same rules as strings: start at 0, negatives count from the end.

```python
nums = [10, 20, 30, 40, 50]
nums[0]    # 10
nums[-1]   # 50
```

### Slicing
`list[start:stop:step]`; `stop` is excluded.

```python
nums[1:4]    # [20, 30, 40]
nums[:3]     # [10, 20, 30]
nums[2:]     # [30, 40, 50]
nums[::2]    # [10, 30, 50]
```

### Changing an element
Assign to an index.

```python
nums[1] = 25     # [10, 25, 30, 40, 50]
```

### Adding elements
```python
a = [1, 2]

a.append(3)          # [1, 2, 3]       adds ONE item to the end
a.append([4, 5])     # [1, 2, 3, [4, 5]]   a list becomes a single nested item

b = [1, 2]
b.extend([3, 4])     # [1, 2, 3, 4]    adds EACH item of an iterable

c = [1, 2, 4]
c.insert(2, 3)       # [1, 2, 3, 4]    insert(index, value)
```

### Removing elements
```python
d = [10, 20, 30, 40, 50]

del d[2]       # [10, 20, 40, 50]   by index
d.remove(40)   # [10, 20, 50]       first match by value
d.pop()        # returns 50; list is now [10, 20]   (last item)
d.pop(0)       # returns 10; list is now [20]       (by index)
```

### Sorting and reversing
Both change the list in place.

```python
e = [5, 2, 8, 1]
e.sort()                # [1, 2, 5, 8]
e.sort(reverse=True)    # [8, 5, 2, 1]
e.reverse()             # [1, 2, 5, 8]
```

### Counting
```python
[1, 2, 2, 3, 2].count(2)   # 3
len([1, 2, 2, 3, 2])       # 5
```

### Joining lists
```python
[1, "a"] + [2, 1, "d"]    # [1, "a", 2, 1, "d"]
```

### Copying vs. aliasing
`B = A` does **not** copy. Both names point to the same list, so changing one changes the other.

```python
A = ["rock", 10]
B = A
A[0] = "jazz"
B[0]     # "jazz"  (same list)
```

To get an independent copy, clone it with a full slice or `.copy()`.

```python
A = ["rock", 10]
B = A[:]          # or A.copy()
A[0] = "jazz"
B[0]     # "rock"  (unaffected)
```

Note: this is a shallow copy. Nested lists inside are still shared.

---

## 6. Tuples

A tuple is an ordered, **immutable** collection written in parentheses. Indexing and slicing work like lists; item assignment does not.

```python
point = (3, 7, 3, 9)
point[0]       # 3
point[1:3]     # (7, 3)
point[0] = 1   # TypeError: tuples can't be changed
```

### Tuple tools
```python
point.count(3)    # 2    how many times 3 appears
point.index(7)    # 1    position of first 7 (ValueError if absent)
len(point)        # 4    number of items
min(point)        # 3
max(point)        # 9
sum(point)        # 22   numeric tuples only
```

---

## Quick Reference

| Task | Tool |
|---|---|
| Add a note to code | `# comment` |
| Store a value | `name = value` |
| Show output | `print()` |
| Join strings / lists | `+` |
| Count characters / items | `len()` |
| Grab one item | `x[i]` |
| Grab a range | `x[a:b]` |
| Change case | `.lower()` / `.upper()` |
| Trim spaces | `.strip()` |
| Swap text | `.replace(old, new)` |
| Break into pieces | `.split(sep)` |
| Convert type | `int()` / `float()` / `str()` |
| Add one item to list | `.append(x)` |
| Add many items to list | `.extend(iterable)` |
| Insert at position | `.insert(i, x)` |
| Remove by index | `del lst[i]` / `.pop(i)` |
| Remove by value | `.remove(x)` |
| Sort / reverse list | `.sort()` / `.reverse()` |
| Count occurrences | `.count(x)` |
| Independent list copy | `lst[:]` / `.copy()` |
| Position of a value (tuple) | `.index(x)` |
| Smallest / largest / total | `min()` / `max()` / `sum()` |

---

## 7. Glossary

### Core concepts
| Term | Meaning |
|---|---|
| Variable | A named container that holds a value. |
| Data type | The kind of value (int, str, etc.), which determines what operations are allowed. |
| Type casting | Converting a value from one data type to another (also: type conversion, coercion). |
| Expression | Operators and operands combined into something that evaluates to a value. |
| Operator | A symbol that performs an operation on values (`+`, `*`, `=`). |
| Operand | A value an operator acts on. In `3 + 4`, the operands are 3 and 4. |
| Assignment operator | `=`; stores the value on the right into the variable on the left. |
| Immutable | Cannot be changed after creation (int, float, bool, str, tuple). |
| Mutable | Can be changed after creation (list). |
| Boolean | A logical value: `True` or `False` (1 or 0). |

### Numbers
| Term | Meaning |
|---|---|
| Integer | A whole number: positive, negative, or zero. |
| Float | A number with a decimal part; `float()` converts a value to one. |
| Arithmetic operations | Addition, subtraction, multiplication, division. |
| Mathematical conventions | Agreed-upon notation and rules, such as order of operations. |

### Strings and sequences
| Term | Meaning |
|---|---|
| String | A sequence of Unicode characters representing text. |
| Sequence | An ordered collection accessed by position (string, list, tuple). |
| Substring | A contiguous part of a string. |
| Slicing | Extracting a portion of a sequence with `[start:stop]`. |
| Stride | The step size in a slice (`[::2]` takes every second item). |
| Negative indexing | Counting from the end: `-1` is the last item. |
| Concatenate | Join strings (or lists) end to end. |
| Replicate | Repeat a string with `*`, e.g. `"ab" * 3`. |
| Manipulate | Modify a string, or build a new one from it. |
| Delimiter | The character a string is split on, e.g. the comma in `split(",")`. |

### Lists and tuples
| Term | Meaning |
|---|---|
| Index | The numeric position of an item in a sequence. |
| List | An ordered, mutable collection in `[ ]`. |
| Tuple | An ordered, immutable collection in `( )`. |
| Nested list | A list stored as an item inside another list. |
| Alias (copy by reference) | Two names pointing to the same list; edits show through both. |
| Clone | An independent copy of a list, made with `[:]` or `.copy()`. |
| Shallow copy | A copy whose nested objects are still shared with the original. |
| In place | A method that changes the original object (`sort`, `append`, `reverse`). |

### Symbols
| Symbol | Name | Use |
|---|---|---|
| `*` | Asterisk | Multiplication, string repetition |
| `/` | Forward slash | Division |
| `\` | Backslash | Starts an escape sequence |
| `:` | Colon | Starts an indented block; separates slice bounds |
| `()` | Parentheses | Call a function; group expressions; define tuples |
| `[]` | Square brackets | Define lists; index and slice |
| `' '` / `" "` | Single / double quotes | Delimit strings |
| Special characters | | Anything that isn't a letter or digit (symbols, punctuation, accents) |
| Escape sequence | | A backslash plus character(s) with special meaning, e.g. `\n` |

### Industry terms
| Term | Meaning |
|---|---|
| AI | Computer systems performing tasks usually requiring human intelligence. |
| Data science | Extracting knowledge from data: analysis, preparation, and presenting findings. |
| Data engineering | Turning raw data into usable information by blending, testing, and optimizing sources. |
| Application development | Planning, designing, building, testing, and deploying software. |
| Foundational | Forming the basic underlying principles. |
