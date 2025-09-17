# Python Basic Data Types

## Integer (int)
- Whole numbers: `42`, `-17`, `0`
- No size limit in Python 3 (can be arbitrarily large)
- Examples: `age = 25`, `count = -5`

## Float (float)
- Decimal numbers: `3.14`, `-2.5`, `0.0`
- Uses decimal point (.) not comma
- Can use scientific notation: `1e6` (1,000,000)
- Examples: `price = 19.99`, `temperature = -5.2`

## String (str)
- Text data enclosed in quotes
- Single quotes: `'hello'`
- Double quotes: `"world"`
- Multi-line: `"""long text"""`
- Examples: `name = "Alice"`, `message = 'Hello World'`

## Boolean (bool)
- Only two values: `True` or `False` (capitalized!)
- Related to 1 and 0: `True == 1`, `False == 0`
- Used in conditions and logic
- Examples: `is_active = True`, `has_permission = False`

## Key Behaviors
- Python is dynamically typed: `x = 5` then `x = "hello"` is valid
- Type conversion: `int("42")`, `str(123)`, `float("3.14")`
- Check type: `type(variable)` or `isinstance(variable, int)`