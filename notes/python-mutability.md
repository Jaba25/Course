# Python Mutability: Mutable vs Immutable Objects

## Mutable Objects (Can Change)
- **Lists**: `[1, 2, 3]`
- **Dictionaries**: `{'name': 'Alice'}`
- **Sets**: `{1, 2, 3}`

```python
# Lists are mutable
my_list = [1, 2, 3]
my_list.append(4)        # Changes the original object
my_list[0] = 10          # Changes the original object
print(my_list)           # [10, 2, 3, 4]

# Dictionaries are mutable
my_dict = {'name': 'Alice'}
my_dict['age'] = 25      # Changes the original object
print(my_dict)           # {'name': 'Alice', 'age': 25}
```

## Immutable Objects (Cannot Change)
- **Integers**: `42`
- **Floats**: `3.14`
- **Strings**: `"hello"`
- **Booleans**: `True`, `False`
- **Tuples**: `(1, 2, 3)`

```python
# Strings are immutable
text = "hello"
text.upper()             # Returns new string, doesn't change original
print(text)              # Still "hello"
new_text = text.upper()  # Must assign to new variable
print(new_text)          # "HELLO"

# Tuples are immutable
my_tuple = (1, 2, 3)
# my_tuple[0] = 10       # This would cause an error!
```

## Why This Matters
- When you pass mutable objects to functions, changes affect the original
- Immutable objects are "safe" - operations create new objects
- This connects to our earlier discussion about object references

## Memory Implications
- Modifying mutable objects changes them in-place
- "Modifying" immutable objects creates entirely new objects