"""
Python Sets: Personal Study Notes
=================================

DISCLAIMER
----------
These notes are my own independent write-up, composed in my own words with
my own examples while studying an introductory Python course. They are not
copied from, endorsed by, or affiliated with Coursera, IBM, or any course
provider.

SOURCE ACKNOWLEDGEMENT
----------------------
Topic and structure inspired by the hands-on lab "Sets in Python" from the
course "Python for Data Science & AI: Hands-On Development":

    https://www.coursera.org/learn/python-for-applied-data-science-ai/ungradedLti/o5YUI/hands-on-lab-sets

Original lab authors:
    Author:             Joseph Santarcangelo
                        https://www.linkedin.com/in/joseph-s-50398b136/
    Other contributors: Mavis Zhou
                        https://www.linkedin.com/in/jiahui-mavis-zhou-a4537814a

All examples below (programming languages, cities, and so on) are my own and
differ from the original lab material.

Run this file with:  python python_sets_notes.py
"""


def section(title):
    """Print a visible header so the output is easy to follow."""
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# ----------------------------------------------------------------------
# 1. WHAT IS A SET?
# ----------------------------------------------------------------------
# A set is an UNORDERED collection of UNIQUE items, written in curly braces.
# Duplicates are dropped automatically. Because sets are unordered, you
# cannot index them (my_set[0] raises a TypeError), and the print order
# may differ from the order you typed.

section("1. Creating sets")

languages = {"python", "java", "go", "python", "rust", "java", "python"}
print("Duplicates removed:", languages)
print("Number of items:", len(languages))

# Creating a set from a list (or any iterable) with set().
visited = ["Rome", "Oslo", "Rome", "Lima", "Oslo", "Kyoto"]
unique_visited = set(visited)
print("Unique cities:", unique_visited)

# set() on a string splits it into unique characters.
print("Unique letters in 'banana':", set("banana"))

# GOTCHA: {} creates an empty DICTIONARY, not an empty set.
empty_dict = {}
empty_set = set()
print("type({}) ->", type(empty_dict).__name__)
print("type(set()) ->", type(empty_set).__name__)

# Sets can only contain HASHABLE (immutable) items.
# Numbers, strings, and tuples are fine. Lists and other sets are not.
mixed = {42, "text", 3.14, (1, 2)}
print("Mixed immutable items:", mixed)
try:
    bad = {[1, 2], 3}
except TypeError as err:
    print("Lists are not allowed in a set ->", err)

# A common use: removing duplicates from a list.
scores = [90, 85, 90, 70, 85, 100]
print("Sorted unique scores:", sorted(set(scores)))

# Sum behaves differently: duplicates count in a list but not in a set.
numbers_list = [3, 3, 4, 4]
numbers_set = set(numbers_list)
print("sum(list) =", sum(numbers_list), "| sum(set) =", sum(numbers_set))


# ----------------------------------------------------------------------
# 2. CHANGING A SET
# ----------------------------------------------------------------------
section("2. Adding, removing, and checking items")

fruits = {"apple", "pear", "plum"}

# add(): insert one item. Adding an existing item changes nothing.
fruits.add("cherry")
fruits.add("cherry")  # no effect, already present
print("After add:", fruits)

# update(): add many items at once from any iterable.
fruits.update(["fig", "date"])
print("After update:", fruits)

# remove(): delete an item; raises KeyError if it is missing.
fruits.remove("pear")
print("After remove:", fruits)

try:
    fruits.remove("banana")
except KeyError:
    print("remove() raised KeyError because 'banana' is not in the set")

# discard(): delete an item; does nothing if it is missing (safer).
fruits.discard("banana")
print("discard() on a missing item is silent:", fruits)

# pop(): remove and return an ARBITRARY item (sets have no order).
removed = fruits.pop()
print("pop() removed:", removed)

# in / not in: fast membership test.
print("'apple' in fruits ->", "apple" in fruits)
print("'kiwi' not in fruits ->", "kiwi" not in fruits)

# clear(): empty the set.
fruits.clear()
print("After clear:", fruits)


# ----------------------------------------------------------------------
# 3. SET LOGIC (MATH-STYLE OPERATIONS)
# ----------------------------------------------------------------------
# These mirror Venn diagrams. Each has an operator form and a method form.
# Operators need two sets; methods accept any iterable.

section("3. Set logic operations")

backend = {"python", "java", "go", "sql"}
frontend = {"javascript", "typescript", "sql", "css"}

print("backend :", sorted(backend))
print("frontend:", sorted(frontend))

# Intersection: items present in BOTH sets.
print("\nIntersection (&)       :", backend & frontend)
print("intersection()         :", backend.intersection(frontend))

# Union: items present in EITHER set (everything, no duplicates).
print("\nUnion (|)              :", sorted(backend | frontend))
print("union()                :", sorted(backend.union(frontend)))

# Difference: items in the first set but NOT in the second. Order matters.
print("\nDifference backend - frontend:", sorted(backend - frontend))
print("difference() reversed        :", sorted(frontend.difference(backend)))

# Symmetric difference: items in exactly ONE of the two sets
# (union minus intersection).
print("\nSymmetric difference (^):", sorted(backend ^ frontend))
print("symmetric_difference()  :", sorted(backend.symmetric_difference(frontend)))


# ----------------------------------------------------------------------
# 4. SUBSET, SUPERSET, DISJOINT
# ----------------------------------------------------------------------
section("4. Comparing sets")

all_pets = {"cat", "dog", "hamster", "parrot", "fish"}
furry = {"cat", "dog", "hamster"}
reptiles = {"gecko", "snake"}

# issubset: every item of the first set is inside the second.
print("furry is subset of all_pets    :", furry.issubset(all_pets))
print("same using <=                  :", furry <= all_pets)

# issuperset: the first set contains every item of the second.
print("all_pets is superset of furry  :", all_pets.issuperset(furry))
print("same using >=                  :", all_pets >= furry)

# A set is always a subset and superset of itself.
print("furry <= furry                 :", furry <= furry)
# Strictly smaller (proper subset) excludes equality.
print("furry < furry (proper subset)  :", furry < furry)

# isdisjoint: the two sets share nothing.
print("furry and reptiles disjoint    :", furry.isdisjoint(reptiles))
print("furry and all_pets disjoint    :", furry.isdisjoint(all_pets))

# Equality ignores order.
print("{1, 2, 3} == {3, 2, 1}         :", {1, 2, 3} == {3, 2, 1})


# ----------------------------------------------------------------------
# 5. IN-PLACE VERSIONS
# ----------------------------------------------------------------------
# The methods above return NEW sets. Their "_update" forms change the
# original set instead.

section("5. In-place operations")

team = {"Ana", "Ben", "Cleo"}
team.update({"Dev"})               # same idea as |=
print("After update:", sorted(team))

team.intersection_update({"Ana", "Cleo", "Dev", "Eli"})   # same as &=
print("After intersection_update:", sorted(team))

team.difference_update({"Dev"})    # same as -=
print("After difference_update:", sorted(team))


# ----------------------------------------------------------------------
# 6. FROZENSET
# ----------------------------------------------------------------------
# An immutable set. Because it is hashable, it can live inside another set
# or be used as a dictionary key.

section("6. frozenset")

fixed = frozenset({"red", "green", "blue"})
print("frozenset:", sorted(fixed))
nested = {fixed, frozenset({"cyan", "magenta"})}
print("Set of frozensets has", len(nested), "items")
try:
    fixed.add("black")
except AttributeError as err:
    print("frozenset cannot be modified ->", err)


# ----------------------------------------------------------------------
# 7. PRACTICAL EXAMPLE
# ----------------------------------------------------------------------
section("7. Practical example: comparing two guest lists")

friday_guests = ["Mia", "Noah", "Zoe", "Liam", "Mia"]    # Mia listed twice
saturday_guests = ["Zoe", "Ava", "Noah", "Ethan"]

fri = set(friday_guests)
sat = set(saturday_guests)

print("Came both nights :", sorted(fri & sat))
print("Only on Friday   :", sorted(fri - sat))
print("Only on Saturday :", sorted(sat - fri))
print("Total unique     :", len(fri | sat))


# ----------------------------------------------------------------------
# 8. PRACTICE EXERCISES (with answers)
# ----------------------------------------------------------------------
section("8. Practice exercises")

# Exercise 1: Turn ["tea", "coffee", "tea", "juice"] into a set.
ex1 = set(["tea", "coffee", "tea", "juice"])
print("Ex1:", ex1)

# Exercise 2: For nums = [5, 5, 5, 2] and set(nums),
# are the sums equal?
nums = [5, 5, 5, 2]
print("Ex2: sum(list) =", sum(nums), "| sum(set) =", sum(set(nums)),
      "| equal?", sum(nums) == sum(set(nums)))

# Exercise 3: Build the union of two sets of colors.
warm = {"red", "orange", "yellow"}
cool = {"blue", "green", "yellow"}
ex3 = warm | cool
print("Ex3:", sorted(ex3))

# Exercise 4: Is 'warm' a subset of the union?
print("Ex4:", warm.issubset(ex3))


# ----------------------------------------------------------------------
# QUICK REFERENCE
# ----------------------------------------------------------------------
# Create            {1, 2}  |  set(iterable)  |  set()  (empty)
# Add one           s.add(x)
# Add many          s.update(iterable)
# Remove (strict)   s.remove(x)      -> KeyError if missing
# Remove (safe)     s.discard(x)
# Remove any        s.pop()
# Empty it          s.clear()
# Membership        x in s
# Size              len(s)
# Intersection      a & b   |  a.intersection(b)
# Union             a | b   |  a.union(b)
# Difference        a - b   |  a.difference(b)
# Symmetric diff    a ^ b   |  a.symmetric_difference(b)
# Subset            a <= b  |  a.issubset(b)
# Superset          a >= b  |  a.issuperset(b)
# No overlap        a.isdisjoint(b)
# Immutable set     frozenset(iterable)
