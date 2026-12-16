"""
Reading Text Files in Python
============================

Attribution
-----------
This script is an original rewrite of the lab "Reading Files in Python"
(PY0101EN, Module 4), part of the "Python for Applied Data Science and AI"
course by IBM Skills Network, available on Coursera:
https://www.coursera.org/learn/python-for-applied-data-science-ai

Original lab authors: Joseph Santarcangelo; contributor: Mavis Zhou.
Original material (c) IBM Corporation 2023. All rights reserved.
The explanations and code here are reworded and restructured; this is not
an official IBM or Coursera document.

Topics covered
--------------
1. Downloading the sample file
2. Opening, inspecting and closing a file manually
3. Using the `with` statement
4. Reading a file in pieces: characters, lines, loops, lists
"""

import os
import urllib.request

SAMPLE_URL = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBMDeveloperSkillsNetwork-PY0101EN-SkillsNetwork/labs/Module%204/data/example1.txt"
)
PATH = "example1.txt"


def download_sample(url=SAMPLE_URL, path=PATH):
    """Fetch the sample text file if it is not already on disk."""
    if not os.path.exists(path):
        urllib.request.urlretrieve(url, path)
    print(f"Ready: {path} ({os.path.getsize(path)} bytes)")


def manual_open_close(path):
    """open() returns a file object; close() must be called when finished."""
    print("\n=== Manual open / close ===")
    f = open(path, "r")  # "r" (read) is the default mode; "w" is write mode
    print("Name:", f.name)
    print("Mode:", f.mode)

    content = f.read()
    print("Raw content (note the \\n newline markers):")
    print(repr(content))
    print("Printed normally:")
    print(content)
    print("Type of content:", type(content))

    f.close()  # releases the underlying resource
    print("Closed?", f.closed)


def with_statement(path):
    """`with` closes the file automatically, even if an error occurs."""
    print("\n=== Using 'with' ===")
    with open(path, "r") as f:
        content = f.read()
        print(content)
    print("Closed after the block?", f.closed)
    print("Content is still available:", content == content)


def read_by_characters(path):
    """read(n) returns the next n characters; the position advances each call."""
    print("\n=== Reading by character count ===")
    with open(path, "r") as f:
        print("First 4:", f.read(4))

    with open(path, "r") as f:
        for n in (4, 4, 7, 15):
            print(f"Next {n}:", f.read(n))

    with open(path, "r") as f:
        for n in (16, 5, 9):
            print(f"Next {n}:", f.read(n))


def read_by_line(path):
    """readline() returns one line; an optional size caps the characters."""
    print("\n=== Reading by line ===")
    with open(path, "r") as f:
        print("First line:", f.readline())

    with open(path, "r") as f:
        # readline(20) stops at 20 characters or the end of the line,
        # whichever comes first. It never crosses into the next line.
        print(f.readline(20))
        # read(20) has no such limit and continues from the current position.
        print(f.read(20))


def iterate_lines(path):
    """A file object is iterable and yields one line per loop pass."""
    print("\n=== Looping over lines ===")
    with open(path, "r") as f:
        for i, line in enumerate(f):
            print(f"Line {i}: {line}")


def lines_as_list(path):
    """readlines() loads every line into a list."""
    print("\n=== Lines as a list ===")
    with open(path, "r") as f:
        lines = f.readlines()
    for i, line in enumerate(lines[:3]):
        print(f"lines[{i}] = {line!r}")


def main():
    download_sample()
    manual_open_close(PATH)
    with_statement(PATH)
    read_by_characters(PATH)
    read_by_line(PATH)
    iterate_lines(PATH)
    lines_as_list(PATH)


if __name__ == "__main__":
    main()
