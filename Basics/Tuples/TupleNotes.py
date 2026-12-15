"""
Python Tuples: Personal Study Notes
===================================

DISCLAIMER
----------
These notes are my own independent write-up, composed in my own words with
my own examples while studying an introductory Python course. They are not
copied from, endorsed by, or affiliated with Coursera, IBM, or any course
provider.

SOURCE ACKNOWLEDGEMENT
----------------------
Topic and structure inspired by the hands-on lab "Tuples in Python" from the
course "Python for Data Science & AI: Hands-On Development":

    https://www.coursera.org/learn/python-for-applied-data-science-ai/

Original lab authors:
    Author:             Joseph Santarcangelo
                        https://www.linkedin.com/in/joseph-s-50398b136/
    Other contributors: Mavis Zhou
                        https://www.linkedin.com/in/jiahui-mavis-zhou-a4537814a

All examples below (planets, coordinates, temperatures, and so on) are my
own and differ from the original lab material.

Run this file with:  python python_tuples_notes.py
"""


def section(title):
    """Print a visible header so the output is easy to follow."""
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# ----------------------------------------------------------------------
# 1. WHAT IS A TUPLE?
# ----------------------------------------------------------------------
# A tuple is an ORDERED, IMMUTABLE collection written in parentheses.
# It can hold mixed types. "Immutable" means you cannot change, add, or
# remove items after creation.

section("1. Creating tuples")

planet = ("Mars", 4, 227.9)      # str, int, float together
print("planet:", planet)
print("type  :", type(planet).__name__)

# Parentheses are optional; the commas make the tuple.
colors = "red", "green", "blue"
print("Without parentheses:", colors)

# GOTCHA: a one-item tuple needs a trailing comma.
not_a_tuple = (5)
one_item = (5,)
print("(5)  is a", type(not_a_tuple).__name__)
print("(5,) is a", type(one_item).__name__)

# An empty tuple.
empty = ()
print("Empty tuple length:", len(empty))

# tuple() converts other iterables.
print("From list  :", tuple([1, 2, 3]))
print("From string:", tuple("abc"))


# ----------------------------------------------------------------------
# 2. INDEXING
# ----------------------------------------------------------------------
# Positions start at 0. Negative indexes count from the end (-1 = last).

section("2. Indexing")

print("planet[0] =", planet[0])
print("planet[1] =", planet[1])
print("planet[2] =", planet[2])

# Check the type of each item.
for i, item in enumerate(planet):
    print(f"  index {i}: {item!r} is {type(item).__name__}")

# Negative indexing.
print("planet[-1] =", planet[-1], "(last)")
print("planet[-2] =", planet[-2])
print("planet[-3] =", planet[-3], "(same as planet[0])")

# Out-of-range indexes raise IndexError.
try:
    planet[3]
except IndexError as err:
    print("planet[3] ->", err)


# ----------------------------------------------------------------------
# 3. CONCATENATION AND REPETITION
# ----------------------------------------------------------------------
# Tuples can't change, but you can BUILD new ones from existing ones.

section("3. Concatenation and repetition")

base = ("north", "south")
extended = base + ("east", "west")     # + joins tuples
print("Joined  :", extended)
print("Original untouched:", base)

print("Repeated:", ("ha",) * 3)         # * repeats


# ----------------------------------------------------------------------
# 4. SLICING AND LENGTH
# ----------------------------------------------------------------------
# t[start:stop:step] returns a NEW tuple. stop is excluded.

section("4. Slicing and length")

days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")

print("len(days)    :", len(days))
print("days[0:3]    :", days[0:3])
print("days[4:]     :", days[4:])
print("days[:2]     :", days[:2])
print("days[-2:]    :", days[-2:])
print("days[::2]    :", days[::2])
print("days[::-1]   :", days[::-1], "(reversed)")


# ----------------------------------------------------------------------
# 5. IMMUTABILITY
# ----------------------------------------------------------------------
section("5. Immutability")

point = (10, 20)
try:
    point[0] = 99
except TypeError as err:
    print("Item assignment fails ->", err)

# To "change" a tuple, build a new one and rebind the name.
point = (99,) + point[1:]
print("Rebuilt tuple:", point)

# Because tuples are immutable, they are hashable and can be dict keys
# or set members (lists cannot).
grid = {(0, 0): "start", (3, 4): "goal"}
print("Tuple as dict key:", grid[(3, 4)])

# Caveat: a mutable object INSIDE a tuple can still change.
holder = ("label", [1, 2])
holder[1].append(3)
print("List inside a tuple can change:", holder)


# ----------------------------------------------------------------------
# 6. SORTING
# ----------------------------------------------------------------------
# Tuples have no .sort() method. The built-in sorted() returns a NEW LIST.

section("6. Sorting")

temps = (21, 18, 25, 18, 30, 12)
print("Ascending :", sorted(temps))
print("Descending:", sorted(temps, reverse=True))
print("Back to tuple:", tuple(sorted(temps)))
print("Original unchanged:", temps)


# ----------------------------------------------------------------------
# 7. USEFUL TUPLE TOOLS
# ----------------------------------------------------------------------
section("7. Built-in helpers")

nums = (4, 8, 15, 8, 16, 23, 8)

print("count(8)   :", nums.count(8))     # occurrences
print("index(15)  :", nums.index(15))    # first position
print("min / max  :", min(nums), "/", max(nums))
print("sum        :", sum(nums))
print("15 in nums :", 15 in nums)
print("99 in nums :", 99 in nums)

try:
    nums.index(99)
except ValueError as err:
    print("index(99) ->", err)

# find() belongs to STRINGS, not tuples; it returns -1 if not found.
print("'planet'.find('n') =", "planet".find("n"))
print("'planet'.find('z') =", "planet".find("z"))


# ----------------------------------------------------------------------
# 8. NESTED TUPLES
# ----------------------------------------------------------------------
# A tuple can contain tuples. Chain indexes to go deeper:
# outer[i][j][k] ...

section("8. Nested tuples")

trip = (
    "Lisbon",                       # 0
    2025,                           # 1
    ("train", "bus"),               # 2
    (3, 5),                         # 3
    ("hotel", ("Alfama", 4)),       # 4
)

for i, item in enumerate(trip):
    print(f"trip[{i}] =", item)

print()
print("trip[2][0]    =", trip[2][0])        # "train"
print("trip[3][1]    =", trip[3][1])        # 5
print("trip[4][0]    =", trip[4][0])        # "hotel"
print("trip[4][1]    =", trip[4][1])        # ("Alfama", 4)
print("trip[4][1][0] =", trip[4][1][0])     # "Alfama"
print("trip[4][1][1] =", trip[4][1][1])     # 4
print("trip[2][1][0] =", trip[2][1][0])     # "b" (first letter of "bus")

# Reading the path trip[4][1][0]:
#   trip[4]       -> ("hotel", ("Alfama", 4))
#   trip[4][1]    -> ("Alfama", 4)
#   trip[4][1][0] -> "Alfama"


# ----------------------------------------------------------------------
# 9. UNPACKING
# ----------------------------------------------------------------------
section("9. Unpacking")

coords = (51.5, -0.12)
lat, lon = coords
print("lat =", lat, "| lon =", lon)

# Swap two variables with tuples.
x, y = 1, 2
x, y = y, x
print("Swapped:", x, y)

# Star unpacking collects the leftovers into a list.
first, *middle, last = (1, 2, 3, 4, 5)
print("first:", first, "| middle:", middle, "| last:", last)

# Functions that return several values actually return one tuple.
def min_max(values):
    return min(values), max(values)

print("min_max((7, 2, 9)) ->", min_max((7, 2, 9)))


# ----------------------------------------------------------------------
# 10. PRACTICE EXERCISES (with answers)
# ----------------------------------------------------------------------
section("10. Practice exercises")

fruits = ("apple", "banana", "cherry", "date", "elderberry", "fig")

# Exercise 1: length of the tuple.
print("Ex1:", len(fruits))

# Exercise 2: element at index 3.
print("Ex2:", fruits[3])

# Exercise 3: slice indexes 2, 3 and 4.
print("Ex3:", fruits[2:5])

# Exercise 4: first two elements.
print("Ex4:", fruits[:2])

# Exercise 5: position of 'n' in "banana".
print("Ex5:", "banana".find("n"))

# Exercise 6: sorted list from a tuple.
print("Ex6:", sorted((-8, 3, -1)))


# ----------------------------------------------------------------------
# QUICK REFERENCE
# ----------------------------------------------------------------------
# Create          (1, 2)  |  1, 2  |  (1,)  one item  |  ()  empty
# Convert         tuple(iterable)
# Index           t[0]  t[-1]
# Slice           t[a:b]  t[a:b:step]
# Join / repeat   t1 + t2  |  t * 3
# Length          len(t)
# Sort            sorted(t)  -> new list
# Count           t.count(x)
# Position        t.index(x)  -> ValueError if missing
# Min / max / sum min(t)  max(t)  sum(t)
# Membership      x in t
# Nested access   t[i][j][k]
# Unpack          a, b = t   |  first, *rest = t
