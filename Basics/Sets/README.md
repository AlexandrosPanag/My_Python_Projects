# Python Sets: Summary

> **Disclaimer:** Independent study notes, written in my own words with my own examples. Not copied from, endorsed by, or affiliated with Coursera, IBM, or any course provider.
>
> **Source:** Topic inspired by the lab "Sets in Python" from [Python for Data Science & AI: Hands-On Development](https://www.coursera.org/learn/python-for-applied-data-science-ai/ungradedLti/o5YUI/hands-on-lab-sets). Authors: [Joseph Santarcangelo](https://www.linkedin.com/in/joseph-s-50398b136/); contributor: [Mavis Zhou](https://www.linkedin.com/in/jiahui-mavis-zhou-a4537814a).

Full notes: `python_sets_notes.py`

---

## Key Ideas

A set is an **unordered** collection of **unique** items in `{}`. Duplicates vanish automatically, and there is no indexing.

```python
langs = {"python", "go", "python", "rust"}   # {"python", "go", "rust"}
set([3, 3, 4])                                # {3, 4}
set()                                         # empty set ({} is a dict!)
```

Items must be hashable (numbers, strings, tuples). Lists are not allowed.

## Changing a Set

| Task | Code |
|---|---|
| Add one | `s.add(x)` |
| Add many | `s.update(iterable)` |
| Remove (error if missing) | `s.remove(x)` |
| Remove (safe) | `s.discard(x)` |
| Remove arbitrary item | `s.pop()` |
| Empty it | `s.clear()` |
| Membership test | `x in s` |

## Set Logic

| Operation | Operator | Method | Result |
|---|---|---|---|
| Intersection | `a & b` | `a.intersection(b)` | In both |
| Union | `a \| b` | `a.union(b)` | In either |
| Difference | `a - b` | `a.difference(b)` | In `a` only |
| Symmetric difference | `a ^ b` | `a.symmetric_difference(b)` | In exactly one |

## Comparing Sets

| Check | Operator | Method |
|---|---|---|
| Subset | `a <= b` | `a.issubset(b)` |
| Superset | `a >= b` | `a.issuperset(b)` |
| No overlap | n/a | `a.isdisjoint(b)` |

Equality ignores order: `{1, 2, 3} == {3, 2, 1}` is `True`.

## Extras

- **In-place versions:** `update`, `intersection_update`, `difference_update` modify the original set.
- **`frozenset`:** an immutable set, usable inside other sets or as a dict key.
- **Common use:** removing duplicates from a list with `set(my_list)`.
- **Gotcha:** `sum(list)` counts duplicates; `sum(set(list))` does not.
