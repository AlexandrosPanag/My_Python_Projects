"""
Working with Two-Dimensional NumPy Arrays
=========================================

Attribution
-----------
This script is an original study guide inspired by the lab "2D Numpy in
Python" (PY0101EN, Module 5) from the "Python for Applied Data Science and
AI" course by IBM Skills Network, available on Coursera:
https://www.coursera.org/learn/python-for-applied-data-science-ai

Original lab authors: Joseph Santarcangelo; contributor: Mavis Zhou.
Original material (c) IBM Corporation 2023. All rights reserved.
The explanations, examples and exercises below are my own wording and use
different sample data; this is not an official IBM or Coursera document.

Requires: pip install numpy

Contents
--------
1. Building a 2-D array and inspecting it
2. Indexing and slicing rows/columns
3. Element-wise arithmetic
4. Matrix multiplication and transpose
5. Exercises
"""

import numpy as np


def heading(text):
    print(f"\n--- {text} ---")


# ---------------------------------------------------------------------------
# 1. Building and inspecting
# ---------------------------------------------------------------------------
def build_and_inspect():
    heading("Building a 2-D array")
    # A list of equally long lists becomes a matrix.
    scores = [[70, 82, 91],
              [64, 75, 88],
              [90, 85, 79],
              [55, 60, 72]]
    grid = np.array(scores)
    print(grid)

    print("ndim :", grid.ndim)    # number of axes -> 2
    print("shape:", grid.shape)   # (rows, columns) -> (4, 3)
    print("size :", grid.size)    # total cells -> 12
    print("dtype:", grid.dtype)   # one type shared by every cell
    return grid


# ---------------------------------------------------------------------------
# 2. Indexing and slicing
# ---------------------------------------------------------------------------
def indexing(grid):
    heading("Indexing")
    # Counting starts at 0; the first index is the row, the second the column.
    print("Row 2, column 3 :", grid[1, 2])
    print("Chained form    :", grid[1][2])      # same cell, two steps

    heading("Slicing")
    print("Row 0, columns 0-1       :", grid[0, 0:2])
    print("Rows 0-1, column 2       :", grid[0:2, 2])
    print("Every row, column 1      :", grid[:, 1])
    print("Row 3 (all columns)      :", grid[3])
    print("Bottom-right 2x2 block:\n", grid[2:, 1:])


# ---------------------------------------------------------------------------
# 3. Element-wise arithmetic
# ---------------------------------------------------------------------------
def elementwise():
    heading("Element-wise arithmetic")
    p = np.array([[3, 1],
                  [4, 2]])
    q = np.array([[5, 0],
                  [1, 6]])

    print("p + q:\n", p + q)       # cell-by-cell addition (shapes must match)
    print("p - q:\n", p - q)
    print("3 * p:\n", 3 * p)       # a single number scales every cell
    print("p * q:\n", p * q)       # cell-by-cell product (Hadamard product),
                                   # NOT matrix multiplication


# ---------------------------------------------------------------------------
# 4. Matrix multiplication and transpose
# ---------------------------------------------------------------------------
def matrix_ops():
    heading("Matrix multiplication")
    # Rule: (m x n) @ (n x k) -> (m x k). Inner sizes must agree.
    left = np.array([[2, 0, 1],
                     [1, 3, 2]])           # 2 x 3
    right = np.array([[1, 4],
                      [0, 1],
                      [2, 2]])             # 3 x 2

    product = np.dot(left, right)          # same as left @ right
    print(product, "with shape", product.shape)

    # Each result cell = (row of left) . (column of right)
    print("Cell [0,0] by hand:", 2 * 1 + 0 * 0 + 1 * 2)

    heading("Applying a function to every cell")
    print(np.sqrt(np.array([[1, 4], [9, 16]])))

    heading("Transpose")
    m = np.array([[1, 2],
                  [3, 4],
                  [5, 6]])                 # 3 x 2
    print(m.T, "with shape", m.T.shape)    # rows and columns swap -> 2 x 3


# ---------------------------------------------------------------------------
# 5. Exercises (with solutions)
# ---------------------------------------------------------------------------
def exercises():
    heading("Exercise 1: convert nested lists and report the size")
    nested = [[2, 4, 6, 8],
              [1, 3, 5, 7],
              [0, 9, 8, 7]]
    arr = np.array(nested)
    print(arr)
    print("size:", arr.size)

    heading("Exercise 2: first row, first two columns")
    print(arr[0, :2])

    heading("Exercise 3: multiply two compatible matrices")
    # arr is 3 x 4, so the partner needs 4 rows.
    partner = np.array([[1, 0],
                        [0, 1],
                        [1, 1],
                        [2, -1]])          # 4 x 2
    result = arr @ partner
    print(result, "with shape", result.shape)

    heading("Exercise 4: why an incompatible product fails")
    try:
        arr @ arr                          # (3 x 4) @ (3 x 4) -> mismatch
    except ValueError as err:
        print("ValueError:", err)


def main():
    grid = build_and_inspect()
    indexing(grid)
    elementwise()
    matrix_ops()
    exercises()


if __name__ == "__main__":
    main()
