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
`s[start:stop]` takes characters from `start` up to, but not including, `stop`.

```python
s[0:3]   # "sci"
s[3:]    # "ence"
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
