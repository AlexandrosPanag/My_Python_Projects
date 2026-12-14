# Python Basics: Personal Study Notes

> **Disclaimer:** These notes are my own independent write-up, composed in my own words with my own examples while studying an introductory Python course. They are not copied from, endorsed by, or affiliated with Coursera or any course provider. The course itself is here: [Python for Data Science & AI: Hands-On Development](https://www.coursera.org/learn/python-for-applied-data-science-ai/home/welcome).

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
```python
"a,b,c".split(",")   # ["a", "b", "c"]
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

## Quick Reference

| Task | Tool |
|---|---|
| Add a note to code | `# comment` |
| Store a value | `name = value` |
| Show output | `print()` |
| Join strings | `+` |
| Count characters | `len()` |
| Grab one character | `s[i]` |
| Grab a range | `s[a:b]` |
| Change case | `.lower()` / `.upper()` |
| Trim spaces | `.strip()` |
| Swap text | `.replace(old, new)` |
| Break into pieces | `.split(sep)` |
| Convert type | `int()` / `float()` / `str()` |

---

## 5. Glossary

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
| Concatenate | Join strings end to end. |
| Replicate | Repeat a string with `*`, e.g. `"ab" * 3`. |
| Manipulate | Modify a string, or build a new one from it. |

### Symbols
| Symbol | Name | Use |
|---|---|---|
| `*` | Asterisk | Multiplication, string repetition |
| `/` | Forward slash | Division |
| `\` | Backslash | Starts an escape sequence |
| `:` | Colon | Starts an indented block; separates slice bounds |
| `()` | Parentheses | Call a function; group expressions |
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
