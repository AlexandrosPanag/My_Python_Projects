"""
One-Dimensional NumPy Arrays
============================

Attribution
-----------
This script is an original rewrite of the lab "1D Numpy in Python"
(PY0101EN, Module 5), part of the "Python for Applied Data Science and AI"
course by IBM Skills Network, available on Coursera:
https://www.coursera.org/learn/python-for-applied-data-science-ai

Original lab authors: Joseph Santarcangelo; contributor: Mavis Zhou.
Original material (c) IBM Corporation 2023. All rights reserved.
The explanations, code and exercise solutions here are reworded and
restructured; this is not an official IBM or Coursera document.

Requires: pip install numpy matplotlib

Plots are saved as PNG files in the current directory (no display needed).

Topics covered
--------------
1. Creating arrays; dtype; version
2. Assigning values, slicing, index lists
3. size / ndim / shape
4. Statistics
5. Element-wise arithmetic and the dot product
6. Math functions and linspace
7. Iteration
8. Vector plots and practice problems
"""

import matplotlib
matplotlib.use("Agg")                # render to files; works without a GUI
import matplotlib.pyplot as plt
import numpy as np


def section(title):
    print(f"\n{'=' * 8} {title} {'=' * 8}")


# --------------------------------------------------------------------------
# 1. Creating arrays
# --------------------------------------------------------------------------
def basics():
    section("Creating arrays")
    # An ndarray has a fixed size and every element shares one type.
    a = np.array([0, 1, 2, 3, 4])
    print("Array:", a)
    for i in range(len(a)):
        print(f"a[{i}] =", a[i])

    print("NumPy version:", np.__version__)
    print("Container type:", type(a))
    print("Element type:", a.dtype)           # e.g. int64

    floats = np.array([3.1, 11.02, 6.2, 213.2, 5.2])
    print("Float array dtype:", floats.dtype)  # float64


# --------------------------------------------------------------------------
# 2. Assignment and slicing
# --------------------------------------------------------------------------
def assignment_and_slicing():
    section("Assignment and slicing")
    c = np.array([20, 1, 2, 3, 4])
    c[0] = 100
    c[4] = 0
    print("After single assignments:", c)

    # Practice: set the second element to 20
    p = np.array([10, 2, 30, 40, 50])
    p[1] = 20
    print("Practice:", p)

    # Slices are [start:stop:step]; stop is excluded.
    # NOTE: a basic slice is a VIEW, so changing it changes the original.
    d = c[1:4]
    print("c[1:4]:", d)
    c[3:5] = 300, 400
    print("After c[3:5] = 300, 400:", c)

    arr = np.array([1, 2, 3, 4, 5, 6, 7])
    print("arr[1:5:2]:", arr[1:5:2])
    print("arr[:4]   :", arr[:4])      # start defaults to 0
    print("arr[4:]   :", arr[4:])      # stop defaults to the end
    print("arr[1:5:] :", arr[1:5:])    # step defaults to 1

    # Practice: even values (positions 1, 3, 5, 7)
    nums = np.array([1, 2, 3, 4, 5, 6, 7, 8])
    print("Even elements:", nums[1::2])

    # A list of positions selects (and can assign to) several elements.
    # Unlike slicing, this "fancy" indexing returns a COPY.
    select = [0, 2, 3, 4]
    print("c[select]:", c[select])
    c[select] = 100000
    print("After c[select] = 100000:", c)


# --------------------------------------------------------------------------
# 3. Attributes
# --------------------------------------------------------------------------
def attributes():
    section("Attributes")
    a = np.array([0, 1, 2, 3, 4])
    print("size :", a.size)     # number of elements
    print("ndim :", a.ndim)     # number of dimensions
    print("shape:", a.shape)    # size along each dimension, as a tuple

    b = np.array([10, 20, 30, 40, 50, 60, 70])
    print("Practice ->", b.size, b.ndim, b.shape)


# --------------------------------------------------------------------------
# 4. Statistics
# --------------------------------------------------------------------------
def statistics():
    section("Statistics")
    a = np.array([1, -1, 1, -1])
    print("mean:", a.mean())
    print("std :", a.std())

    b = np.array([-1, 2, 3, 4, 5])
    print("max:", b.max(), " min:", b.min())

    c = np.array([-10, 201, 43, 94, 502])
    print("Practice: max + min =", c.max() + c.min())


# --------------------------------------------------------------------------
# 5. Arithmetic
# --------------------------------------------------------------------------
def plot_vectors(u, v, z=None, name="vectors.png", labels=("u", "v", "z")):
    """Draw 2-D vectors from the origin and save the figure."""
    fig, ax = plt.subplots()
    ax.arrow(0, 0, *u, head_width=0.05, head_length=0.1, color="r")
    ax.text(*(np.asarray(u) + 0.1), labels[0])
    ax.arrow(0, 0, *v, head_width=0.05, head_length=0.1, color="b")
    ax.text(*(np.asarray(v) + 0.1), labels[1])
    if z is not None:
        ax.arrow(0, 0, *z, head_width=0.05, head_length=0.1, color="k")
        ax.text(*(np.asarray(z) + 0.1), labels[2])
    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    fig.savefig(name)
    plt.close(fig)
    print("Saved plot:", name)


def arithmetic():
    section("Array arithmetic")
    # Operations act element by element on arrays of equal length.
    u, v = np.array([1, 0]), np.array([0, 1])
    z = np.add(u, v)                       # same as u + v
    print("add:", z)
    plot_vectors(u, v, z, "vector_addition.png")

    print("Practice add:", np.add(np.array([10, 11, 12, 13, 14, 15]),
                                  np.array([20, 21, 22, 23, 24, 25])))

    a, b = np.array([10, 20, 30]), np.array([5, 10, 15])
    print("subtract:", np.subtract(a, b))
    print("Practice subtract:", np.subtract(np.array([10, 20, 30, 40, 50, 60]),
                                            np.array([20, 21, 22, 23, 24, 25])))

    x, y = np.array([1, 2]), np.array([2, 1])
    print("multiply (element-wise):", np.multiply(x, y))
    print("Practice multiply:", np.multiply(np.array([10, 20, 30, 40, 50, 60]),
                                            np.array([2, 1, 2, 3, 4, 5])))

    print("divide:", np.divide(np.array([10, 20, 30]), np.array([2, 10, 5])))
    print("Practice divide:", np.divide(np.array([10, 20, 30, 40, 50, 60]),
                                        np.array([3, 5, 10, 8, 2, 33])))

    # Dot product: multiply matching elements, then add them up.
    X, Y = np.array([1, 2]), np.array([3, 2])
    print("dot:", np.dot(X, Y), "= 1*3 + 2*2")
    print("Practice dot:", np.dot(np.array([3, 5]), np.array([2, 4])))

    # A single number is applied ("broadcast") to every element.
    arr = np.array([1, 2, 3, -1])
    print("arr + 1:", arr + 1)
    print("Practice arr + 5:", arr + 5)


# --------------------------------------------------------------------------
# 6. Math functions and linspace
# --------------------------------------------------------------------------
def math_and_linspace():
    section("Math functions and linspace")
    print("pi:", np.pi)
    x = np.array([0, np.pi / 2, np.pi])
    print("sin:", np.sin(x))               # tiny float error at pi is normal

    # linspace(start, stop, num): evenly spaced values, stop included
    print(np.linspace(-2, 2, num=5))
    print(np.linspace(-2, 2, num=9))
    print("Practice:", np.linspace(5, 4, num=6))

    xs = np.linspace(0, 2 * np.pi, num=100)
    ys = np.sin(xs)
    fig, ax = plt.subplots()
    ax.plot(xs, ys)
    fig.savefig("sine_wave.png")
    plt.close(fig)
    print("Saved plot: sine_wave.png")


# --------------------------------------------------------------------------
# 7. Iteration
# --------------------------------------------------------------------------
def iteration():
    section("Iterating")
    arr = np.array([1, 2, 3])
    print("Whole array:", arr)
    for item in arr:
        print(item)


# --------------------------------------------------------------------------
# 8. Practice problems
# --------------------------------------------------------------------------
def practice():
    section("Practice problems")

    print("u - v:", np.array([1, 0]) - np.array([0, 1]))
    print("-2 * z:", -2 * np.array([2, 4]))
    print("[1,2,3,4,5] * [1,0,1,0,1]:",
          np.array([1, 2, 3, 4, 5]) * np.array([1, 0, 1, 0, 1]))

    pairs = [
        ([-1, 1], [1, 1], "dot_perp_1.png"),
        ([1, 0], [0, 1], "dot_perp_2.png"),
        ([1, 1], [0, 1], "dot_angled.png"),
    ]
    for first, second, fname in pairs:
        a, b = np.array(first), np.array(second)
        plot_vectors(a, b, name=fname, labels=("a", "b"))
        print(f"dot({first}, {second}) =", np.dot(a, b))
    # The first two pairs are perpendicular, so their dot product is 0.
    # The third pair is not perpendicular, so it is non-zero.

    arr1, arr2 = np.array([1, 2, 3]), np.array([8, 9, 10])
    print("add     :", np.add(arr1, arr2))
    print("subtract:", np.subtract(arr1, arr2))
    print("multiply:", np.multiply(arr1, arr2))
    print("divide  :", np.divide(arr1, arr2))
    print("dot     :", np.dot(arr1, arr2))

    # Even/odd by value (more robust than guessing start positions)
    for name, arr in (("arr1", np.array([1, 2, 3, 4, 5])),
                      ("arr2", np.array([6, 7, 8, 9, 10]))):
        print(f"{name} even:", arr[arr % 2 == 0], " odd:", arr[arr % 2 == 1])


def main():
    basics()
    assignment_and_slicing()
    attributes()
    statistics()
    arithmetic()
    math_and_linspace()
    iteration()
    practice()


if __name__ == "__main__":
    main()
