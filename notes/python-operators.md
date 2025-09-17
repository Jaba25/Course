# Python Operators: == vs is

## Key Distinction
- `==` is a **comparison operator** that checks for value equality
- `is` is an **identity operator** that checks for object identity (same memory location)
- `=` is the **assignment operator** (different from both above)

## How They Work
- `==` calls the `__eq__` method to compare values
- `is` compares object IDs using `id()` function

## Practical Examples
```python
# Value equality vs identity
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)  # True - same values
print(a is b)  # False - different objects in memory
print(a is c)  # True - same object reference

# With immutable objects (Python optimization)
x = 256
y = 256
print(x == y)  # True
print(x is y)  # True (small integers are cached)

x = 1000
y = 1000
print(x == y)  # True
print(x is y)  # False (larger integers not cached)
```

## When to Use Which
- Use `==` for comparing values (most common)
- Use `is` when checking for None: `if value is None:`
- Use `is` when you specifically need to check object identity

## Common Pitfall
Never use `is` with strings or numbers for comparison unless you understand Python's object caching behavior.
# Var
iable Assignment and Object References

## How Assignment Works
```python
x = 5        # x points to integer object 5
y = x        # y points to the SAME object as x
print(x is y)  # True - same object reference

# With mutable objects (different behavior)
list1 = [1, 2, 3]
list2 = list1        # Both point to same list object
list2.append(4)      # Modifies the shared object
print(list1)         # [1, 2, 3, 4] - original changed!

# vs creating a copy
list3 = [1, 2, 3]
list4 = list3.copy()  # Creates new object
list4.append(4)
print(list3)         # [1, 2, 3] - original unchanged
```

## Key Concept: Variables are References
- Variables don't "contain" values, they **point to** objects
- Assignment creates new references to existing objects
- This matters most with mutable objects (lists, dicts)

## Memory Optimization
- Python reuses small integers (-5 to 256) and some strings
- That's why `x = 5; y = 5; print(x is y)` returns True
- Larger numbers create separate objects