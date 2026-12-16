"""
Writing and Saving Text Files in Python
=======================================

Attribution
-----------
This script is an original rewrite of the lab "Write and Save Files in
Python" (PY0101EN, Module 4), part of the "Python for Applied Data Science
and AI" course by IBM Skills Network, available on Coursera:
https://www.coursera.org/learn/python-for-applied-data-science-ai

Original lab authors: Joseph Santarcangelo; contributor: Mavis Zhou.
Original material (c) IBM Corporation 2023. All rights reserved.
The explanations, code and exercise solution here are reworded and
restructured; this is not an official IBM or Coursera document.

Topics covered
--------------
1. Writing (mode "w") and the overwrite behaviour
2. Appending (mode "a")
3. Combined modes (r+, w+, a+), tell() and seek(), truncate()
4. Copying a file
5. Exercise: purge inactive members from a membership register
"""

import os
import tempfile
from random import randint

# All files are created in a temporary folder so nothing is left behind
# and no write access to the filesystem root is needed.
WORKDIR = tempfile.mkdtemp(prefix="file_lab_")


def p(name):
    return os.path.join(WORKDIR, name)


def show(path, title=None):
    """Print a file's full contents."""
    if title:
        print(title)
    with open(path, "r") as f:
        print(f.read())


# --------------------------------------------------------------------------
# 1. Writing
# --------------------------------------------------------------------------
def demo_write():
    print("=== Writing (mode 'w') ===")
    path = p("Example2.txt")

    with open(path, "w") as f:
        f.write("This is line A")          # no newline added automatically
    show(path)

    # Each write() continues where the previous one ended; add "\n" yourself.
    with open(path, "w") as f:
        f.write("This is line A\n")
        f.write("This is line B\n")
    show(path)

    # Writing the items of a list
    lines = ["This is line A\n", "This is line B\n", "This is line C\n"]
    with open(path, "w") as f:
        for line in lines:
            f.write(line)
    show(path)

    # Mode 'w' wipes existing content as soon as the file is opened.
    with open(path, "w") as f:
        f.write("Overwrite\n")
    show(path)
    return path


# --------------------------------------------------------------------------
# 2. Appending
# --------------------------------------------------------------------------
def demo_append(path):
    print("=== Appending (mode 'a') ===")
    with open(path, "a") as f:        # cursor starts at the end of the file
        f.write("This is line C\n")
        f.write("This is line D\n")
        f.write("This is line E\n")
    show(path)


# --------------------------------------------------------------------------
# 3. Combined modes and the file cursor
# --------------------------------------------------------------------------
def demo_modes(path):
    print("=== Combined modes ===")
    # r+ : read and write, keeps existing data
    # w+ : read and write, erases existing data
    # a+ : read and append, creates the file if missing

    with open(path, "a+") as f:
        f.write("This is line E\n")
        # The cursor sits at the end after writing, so read() finds nothing.
        print("read() right after appending ->", repr(f.read()))

    # Files have a cursor. tell() reports it (in bytes); seek(offset, whence)
    # moves it. whence: 0 = start of file, 1 = current spot, 2 = end of file.
    with open(path, "a+") as f:
        print("Cursor on open:", f.tell())
        print("Read at that spot ->", repr(f.read()) or "nothing")

        f.seek(0, 0)
        print("Cursor after seek(0, 0):", f.tell())
        print("Whole file:")
        print(f.read())
        print("Cursor after reading:", f.tell())

    # r+ overwrites from the cursor onward but does NOT shorten the file,
    # so leftovers from the old, longer content can remain.
    def rewrite(truncate):
        with open(path, "r+") as f:
            f.seek(0, 0)
            for text in ("Line 1", "Line 2", "Line 3", "Line 4", "finished"):
                f.write(text + "\n")
            if truncate:
                f.truncate()          # cut everything after the cursor
            f.seek(0, 0)
            print(f.read())

    print("r+ without truncate (old tail may remain):")
    rewrite(truncate=False)
    print("r+ with truncate (clean result):")
    rewrite(truncate=True)


# --------------------------------------------------------------------------
# 4. Copying a file
# --------------------------------------------------------------------------
def demo_copy(src):
    print("=== Copying a file ===")
    dst = p("Example3.txt")
    with open(src, "r") as source, open(dst, "w") as target:
        for line in source:
            target.write(line)
    show(dst)


# --------------------------------------------------------------------------
# 5. Exercise: remove inactive members
# --------------------------------------------------------------------------
HEADER = "Membership No  Date Joined  Active  \n"
ROW_FMT = "{:^13}  {:<11}  {:<6}\n"
ACTIVE_FLAGS = ("yes", "no")


def _random_date():
    return f"{randint(2015, 2020)}-{randint(1, 12)}-{randint(1, 25)}"


def generate_files(current, old):
    """Create a sample register of 20 members and an archive of 3 ex-members."""
    with open(current, "w") as f:
        f.write(HEADER)
        for _ in range(20):
            f.write(ROW_FMT.format(randint(10000, 99999), _random_date(),
                                   ACTIVE_FLAGS[randint(0, 1)]))
    with open(old, "w") as f:
        f.write(HEADER)
        for _ in range(3):
            f.write(ROW_FMT.format(randint(10000, 99999), _random_date(), "no"))


def clean_files(current, archive):
    """
    Move every member whose Active column is 'no' from `current` to `archive`.
    The header stays in `current`; archived rows are appended unchanged.
    """
    with open(current, "r+") as cur, open(archive, "a+") as arc:
        cur.seek(0)
        header, *members = cur.readlines()

        cur.seek(0)
        cur.write(header)
        for row in members:
            if row.split()[-1].lower() == "no":
                arc.write(row)
            else:
                cur.write(row)
        cur.truncate()                # drop leftover old rows at the end


def check_solution():
    """Self-test mirroring the lab's checks."""
    cur, arc = p("testCurrent.txt"), p("testArchive.txt")
    generate_files(cur, arc)
    with open(cur) as f:
        before_cur = f.readlines()
    with open(arc) as f:
        before_arc = f.readlines()

    clean_files(cur, arc)

    with open(cur) as f:
        after_cur = f.readlines()
    with open(arc) as f:
        after_arc = f.readlines()

    ok = True
    if len(before_cur) + len(before_arc) != len(after_cur) + len(after_arc):
        print("Row counts do not add up.")
        ok = False
    if after_cur[0] != HEADER:
        print("Header missing from current file.")
        ok = False
    for row in after_cur[1:]:
        if row.split()[-1].lower() == "no":
            print("Inactive member still in current file.")
            ok = False
        if row not in before_cur:
            print("Row differs from the original.")
            ok = False
    print("Test Passed" if ok else "Test Failed")


def demo_exercise():
    print("=== Exercise: clean the membership register ===")
    cur, arc = p("members.txt"), p("inactive.txt")
    generate_files(cur, arc)
    clean_files(cur, arc)
    show(cur, "Active members:\n")
    show(arc, "Inactive members:\n")
    check_solution()


def main():
    print(f"Working folder: {WORKDIR}\n")
    path = demo_write()
    demo_append(path)
    demo_modes(path)
    demo_copy(path)
    demo_exercise()


if __name__ == "__main__":
    main()
