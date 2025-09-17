# Python Lists: Creation and Operations

## Creating Lists
```python
# Empty list
a = []
empty_list = list()

# List with initial values
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]
```

## Adding Items
```python
my_list = []

# append() - adds single item to end
my_list.append(10)        # [10]
my_list.append("hello")   # [10, "hello"]

# extend() - adds multiple items from iterable
my_list.extend([1, 2, 3]) # [10, "hello", 1, 2, 3]

# insert() - adds item at specific position
my_list.insert(0, "first") # ["first", 10, "hello", 1, 2, 3]
```

## Removing Items
```python
my_list = [1, 2, 3, 4, 5]

# pop() - removes and returns last item (or at index)
last = my_list.pop()      # Returns 5, list becomes [1, 2, 3, 4]
first = my_list.pop(0)    # Returns 1, list becomes [2, 3, 4]

# remove() - removes first occurrence of value
my_list.remove(3)         # List becomes [2, 4]

# del - removes item at index
del my_list[0]            # List becomes [4]
```

## Accessing Elements
```python
numbers = [10, 20, 30, 40, 50]

# Indexing (starts at 0)
first = numbers[0]        # 10
last = numbers[-1]        # 50 (negative indexing from end)

# Slicing
subset = numbers[1:4]     # [20, 30, 40]
first_three = numbers[:3] # [10, 20, 30]
```

## Key Points
- Lists are ordered and allow duplicates
- Indexing starts at 0
- Negative indices count from the end
- Lists are mutable - all these operations modify the original list