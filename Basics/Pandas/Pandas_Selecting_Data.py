"""
Selecting Data in a Pandas DataFrame
====================================

Attribution
-----------
This script is an original rewrite of the "Practice Lab: Selecting data in
a Dataframe" notebook from the IBM Skills Network material used in the
"Python for Applied Data Science and AI" course on Coursera:
https://www.coursera.org/learn/python-for-applied-data-science-ai

Original lab author: Appalabhaktula Hema.
Original material (c) IBM Corporation 2022. All rights reserved.
The explanations and code here are reworded and restructured; this is not
an official IBM or Coursera document.

Requires: pip install pandas

Topics covered
--------------
1. Building a DataFrame from a dictionary; DataFrame vs Series
2. Picking one or several columns
3. Label-based (loc) vs position-based (iloc) lookups
4. Slicing rows and columns
"""

import pandas as pd


def section(title):
    print(f"\n{'=' * 8} {title} {'=' * 8}")


# --------------------------------------------------------------------------
# 1. DataFrame basics
# --------------------------------------------------------------------------
# A DataFrame is a 2-D table. A Series is a 1-D labelled array; every column
# of a DataFrame is a Series. Dictionary keys become column names and each
# list becomes that column's values.
employees = {
    "Name": ["Rose", "John", "Jane", "Mary"],
    "ID": [1, 2, 3, 4],
    "Department": ["Architect Group", "Software Group", "Design Team", "Infrastructure"],
    "Salary": [100000, 80000, 50000, 60000],
}
df = pd.DataFrame(employees)

section("DataFrame built from a dictionary")
print(df)

# --------------------------------------------------------------------------
# 2. Selecting columns
# --------------------------------------------------------------------------
section("Column selection")

# Double brackets (a list of names) -> DataFrame
id_frame = df[["ID"]]
print(id_frame)
print("Type:", type(id_frame))

# Several columns, in whatever order you list them
print(df[["Department", "Salary", "ID"]])

# Single brackets (one name) -> Series
id_series = df["ID"]
print(id_series)
print("Type:", type(id_series))

# --------------------------------------------------------------------------
# Practice 1-3: a student table
# --------------------------------------------------------------------------
section("Practice: student table")
students = pd.DataFrame({
    "Student": ["David", "Samuel", "Terry", "Evan"],
    "Age": [27, 24, 22, 32],
    "Country": ["UK", "Canada", "China", "USA"],
    "Course": ["Python", "Data Structures", "Machine Learning", "Web Development"],
    "Marks": [85, 72, 89, 76],
})
print(students)

marks = students[["Marks"]]                  # one column, as a DataFrame
print(marks)

country_course = students[["Country", "Course"]]
print(country_course)

student_names = students["Student"]          # one column, as a Series
print(student_names)
print("Type:", type(student_names))

# --------------------------------------------------------------------------
# 3. loc and iloc
# --------------------------------------------------------------------------
# loc  : selects by LABEL;    slice end is INCLUSIVE.
# iloc : selects by POSITION; slice end is EXCLUSIVE.
section("loc and iloc")

print("iloc[0, 0] ->", df.iloc[0, 0])        # first row, first column
print("iloc[0, 2] ->", df.iloc[0, 2])        # first row, third column
print("loc[0, 'Salary'] ->", df.loc[0, "Salary"])  # row label 0, column 'Salary'

# Use Name as the row index so rows can be looked up by name.
# set_index returns a new DataFrame; the original df is unchanged.
by_name = df.set_index("Name")
print(by_name.head())
print("Jane's salary ->", by_name.loc["Jane", "Salary"])

# Practice
print("Jane's department ->", by_name.loc["Jane", "Department"])
print("Mary's salary (iloc) ->", by_name.iloc[3, 2])

# --------------------------------------------------------------------------
# 4. Slicing
# --------------------------------------------------------------------------
# iloc[a:b] covers positions a .. b-1. loc[a:b] covers labels a .. b, both
# included. Integer arguments to loc are labels, not positions, and a label
# that does not exist raises KeyError.
section("Slicing")

print("iloc[0:2, 0:3]")
print(df.iloc[0:2, 0:3])                      # rows 0-1, columns 0-2

print("\nloc[0:2, 'ID':'Department']  (default integer labels)")
print(df.loc[0:2, "ID":"Department"])         # rows 0,1,2

print("\nloc['Rose':'Jane', 'ID':'Department']  (Name as index)")
print(by_name.loc["Rose":"Jane", "ID":"Department"])

# Practice: Name through Department for rows labelled 2 and 3
print("\nPractice: loc[2:3, 'Name':'Department']")
print(df.loc[2:3, "Name":"Department"])
