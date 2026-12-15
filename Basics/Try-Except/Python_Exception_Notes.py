"""
Python Exception Handling: Personal Study Notes
===============================================

DISCLAIMER
----------
These notes are my own independent write-up, composed in my own words with
my own examples while studying an introductory Python course. They are not
copied from, endorsed by, or affiliated with Coursera, IBM, Skills Network,
or any course provider.

SOURCE ACKNOWLEDGEMENT
----------------------
Topic and structure inspired by the hands-on lab "Exception Handling" from
the course "Python for Data Science & AI: Hands-On Development":

    https://www.coursera.org/learn/python-for-applied-data-science-ai/

Original lab author:
    Joseph Santarcangelo
    https://www.linkedin.com/in/joseph-s-50398b136/

All examples below (recipes, temperatures, file reading, and so on) are my
own and differ from the original lab material.

Run this file with:  python python_exception_handling_notes.py
(No keyboard input is needed; test values are hard-coded.)
"""

import math


def section(title):
    """Print a visible header so the output is easy to follow."""
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# ----------------------------------------------------------------------
# 1. WHAT IS AN EXCEPTION?
# ----------------------------------------------------------------------
# An exception is an error that happens WHILE the program runs. If nothing
# handles it, Python stops the program and prints a traceback.
# Below, each error is caught only so the demo can keep going.

section("1. Common built-in exceptions")


def show(label, func):
    """Run func(); print the exception type and message if one is raised."""
    try:
        func()
    except Exception as err:
        print(f"{label:<16} -> {type(err).__name__}: {err}")


# ZeroDivisionError: dividing by zero.
show("Division", lambda: 10 / 0)

# NameError: using a name that was never defined.
show("Undefined name", lambda: undefined_variable + 1)

# IndexError: list position that does not exist.
show("Bad index", lambda: [1, 2, 3][7])

# KeyError: dictionary key that does not exist.
show("Missing key", lambda: {"a": 1}["b"])

# ValueError: right type, unacceptable value.
show("Bad conversion", lambda: int("twelve"))

# TypeError: operation applied to the wrong type.
show("Wrong type", lambda: "5" + 5)

# FileNotFoundError: opening a file that is not there.
show("Missing file", lambda: open("no_such_file.txt"))

# Full list of built-ins: https://docs.python.org/3/library/exceptions.html


# ----------------------------------------------------------------------
# 2. BASIC try / except
# ----------------------------------------------------------------------
# Structure:
#
#   try:
#       risky code
#   except:
#       what to do if ANY exception occurs
#   more code   <- still runs afterwards
#
# If the try block succeeds, the except block is skipped.

section("2. Basic try / except")

portions = 4
try:
    people = 0
    per_person = portions / people
    print("Each person gets", per_person)
except:
    print("Something went wrong with the split.")

print("The program keeps running after the except block.")

# NOTE: a bare `except:` also swallows things like KeyboardInterrupt.
# Prefer `except Exception:` or, better, a specific exception type.


# ----------------------------------------------------------------------
# 3. CATCHING SPECIFIC EXCEPTIONS
# ----------------------------------------------------------------------
# Catch exactly what you expect, and react differently to each case.
# Anything you do NOT list keeps propagating (and may stop the program),
# which is useful: it reveals bugs you did not anticipate.

section("3. Specific exceptions")


def parse_and_halve(text):
    try:
        number = int(text)
        return 100 / number
    except ZeroDivisionError:
        print(f"  '{text}': zero is not allowed here.")
    except ValueError:
        print(f"  '{text}': that is not a whole number.")
    return None


for sample in ["4", "0", "abc"]:
    print(f"Input {sample!r} ->", parse_and_halve(sample))

# Several types in one clause: use a tuple.
try:
    [].pop()                      # IndexError
except (IndexError, KeyError) as err:
    print("Handled together:", type(err).__name__, "-", err)

# Order matters: Python uses the FIRST matching clause. Put specific
# exceptions before general ones (e.g. ValueError before Exception).

# Catch-all as a last resort:
try:
    int(None)                     # TypeError
except ValueError:
    print("value problem")
except Exception as err:
    print("Fallback caught:", type(err).__name__)


# ----------------------------------------------------------------------
# 4. else AND finally
# ----------------------------------------------------------------------
# else    : runs only if the try block raised NOTHING.
# finally : runs ALWAYS, whether or not an exception happened.
#           Typical use: cleanup (closing files, releasing resources).

section("4. else and finally")


def convert_temperature(celsius_text):
    try:
        celsius = float(celsius_text)
        fahrenheit = celsius * 9 / 5 + 32
    except ValueError:
        print(f"  '{celsius_text}' is not a valid temperature.")
    else:
        print(f"  {celsius}C = {fahrenheit}F")
    finally:
        print("  (conversion attempt finished)")


for value in ["25", "hot"]:
    print("Input:", value)
    convert_temperature(value)

# Why use else instead of putting the print inside try?
# Code in `else` is NOT protected by the except clauses, so you only
# catch errors from the lines you actually meant to guard.

# finally runs even when the function returns early:


def returns_early():
    try:
        return "returned from try"
    finally:
        print("  finally still ran")


print(returns_early())


# ----------------------------------------------------------------------
# 5. RAISING YOUR OWN EXCEPTIONS
# ----------------------------------------------------------------------
# Use `raise` to signal that something is wrong in your own code.

section("5. raise")


def set_age(age):
    if age < 0:
        raise ValueError("age cannot be negative")
    return age


try:
    set_age(-3)
except ValueError as err:
    print("Caught:", err)

# Re-raise after logging, to let a caller decide what to do:
try:
    try:
        set_age(-1)
    except ValueError:
        print("Logging the problem...")
        raise                      # same exception continues upward
except ValueError as err:
    print("Outer handler got it:", err)


# ----------------------------------------------------------------------
# 6. PRACTICAL PATTERN: SAFE FILE READ
# ----------------------------------------------------------------------
section("6. Practical example: reading a file safely")


def read_first_line(path):
    handle = None
    try:
        handle = open(path)
        return handle.readline().strip()
    except FileNotFoundError:
        print(f"  File '{path}' does not exist.")
        return None
    finally:
        if handle is not None:
            handle.close()
            print("  File closed.")


print("Result:", read_first_line("missing_notes.txt"))

# Modern shortcut: `with` closes the file for you automatically.
try:
    with open("missing_notes.txt") as f:
        print(f.readline())
except FileNotFoundError:
    print("with-statement version: file not found.")


# ----------------------------------------------------------------------
# 7. PRACTICE EXERCISES (with answers)
# ----------------------------------------------------------------------
section("7. Practice exercises")


# Exercise 1: safe_ratio returns the ratio, or None if the divisor is 0.
def safe_ratio(top, bottom):
    try:
        return top / bottom
    except ZeroDivisionError:
        print("  Error: divisor cannot be zero.")
        return None


print("Ex1:", safe_ratio(9, 3))
print("Ex1:", safe_ratio(9, 0))


# Exercise 2: square root that rejects negative numbers.
# math.sqrt itself raises ValueError for negatives.
def safe_root(value):
    try:
        return math.sqrt(value)
    except ValueError:
        print("  Error: please enter zero or a positive number.")
        return None


print("Ex2:", safe_root(49))
print("Ex2:", safe_root(-4))


# Exercise 3: generic handler. 1 / (n - 3) fails when n == 3.
def reciprocal_shift(n):
    try:
        result = 1 / (n - 3)
        print("  Result:", result)
    except Exception as err:
        print(f"  Calculation failed ({type(err).__name__}).")


print("Ex3:")
reciprocal_shift(5)
reciprocal_shift(3)
reciprocal_shift("x")     # TypeError, also caught by Exception


# Exercise 4: combine everything: try / except / else / finally.
def divide_report(a, b):
    try:
        answer = a / b
    except ZeroDivisionError:
        print("  Cannot divide by zero.")
    except TypeError:
        print("  Both values must be numbers.")
    else:
        print(f"  {a} / {b} = {answer}")
    finally:
        print("  Done.")


print("Ex4:")
divide_report(8, 2)
divide_report(8, 0)
divide_report(8, "two")


# ----------------------------------------------------------------------
# QUICK REFERENCE
# ----------------------------------------------------------------------
# try:                  code that might fail
# except Type:          handle one specific exception
# except (A, B):        handle several types the same way
# except Type as err:   keep the exception object (err)
# except Exception:     broad catch-all (use sparingly)
# else:                 runs only if no exception occurred
# finally:              runs no matter what (cleanup)
# raise Type("msg")     trigger an exception yourself
# raise                 re-raise the current exception
#
# Common types: ZeroDivisionError, NameError, IndexError, KeyError,
#               ValueError, TypeError, FileNotFoundError
