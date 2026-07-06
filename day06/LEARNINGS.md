# AI internship Xeven Solutions Day 6
# Python Lists – Learning Summary

## Overview
- A **list** is an **ordered**, **mutable** collection that can store multiple items of **any data type**.
- Lists allow **duplicate values** and support **indexing** and **slicing**.

---

## Creating a List

```python
numbers = [10, 20, 30]
mixed = [1, "Python", 3.14, True]
```

---

## Accessing Elements

- Positive indexing: `list[0]`
- Negative indexing: `list[-1]`
- Slicing:
  - `list[start:end:step]`
  - `list[1:4]`
  - `list[::2]` → Every second element
  - `list[::3]` → Every third element

---

## Common List Methods

| Method | Purpose |
|--------|---------|
| `append(x)` | Add one item to the end |
| `insert(i, x)` | Insert an item at a specific index |
| `extend(iterable)` | Add multiple items from another iterable |
| `remove(x)` | Remove the first occurrence of a value |
| `pop([i])` | Remove and return an item |
| `clear()` | Remove all items |
| `sort()` | Sort the list in place |
| `reverse()` | Reverse the list |
| `index(x)` | Return the first index of a value |
| `count(x)` | Count occurrences of a value |
| `copy()` | Create a shallow copy |

---

## append() vs insert() vs extend()

| Method | Best Use |
|--------|----------|
| `append()` | Add one item to the end |
| `insert()` | Add one item at a specific position |
| `extend()` | Add multiple items from another iterable |

---

## List Comprehensions

A concise way to create lists.

```python
squares = [x * x for x in range(5)]
evens = [x for x in range(10) if x % 2 == 0]
```

---

## Useful Built-in Functions

| Function | Purpose |
|----------|---------|
| `len()` | Returns the number of elements |
| `sum()` | Returns the sum of all numeric elements |
| `max()` | Returns the largest element |
| `min()` | Returns the smallest element |
| `sorted()` | Returns a new sorted list |

Average of a list:

```python
average = sum(numbers) / len(numbers)
```

---

## Time Complexity

| Operation | Complexity |
|-----------|------------|
| Access by index | **O(1)** |
| Search by value | **O(n)** |
| `append()` | **O(1)** (amortized) |
| `insert()` | **O(n)** |
| `remove()` | **O(n)** |
| `pop()` (last) | **O(1)** |
| `pop(0)` | **O(n)** |
| `sort()` | **O(n log n)** |

---

## Best Practices

- Use **lists** for ordered, changeable collections.
- Prefer **`append()`** over `insert()` whenever possible.
- Use **`extend()`** to add multiple items at once.
- Use **list comprehensions** for concise and readable code.
- Remember that **slicing is Python syntax, not a list method**.

---

## Key Takeaways

- Lists are **ordered**, **mutable**, and allow **duplicate values**.
- They support **indexing**, **slicing**, **iteration**, **sorting**, **searching**, and **modification**.
- Choosing the right list method and understanding its time complexity leads to more efficient Python programs.