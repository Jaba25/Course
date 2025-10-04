# Task 8: Error Handling and Robust Code
# Make your code handle errors gracefully

print("=== Task 8: Error Handling ===\n")

# TODO: Write a function that safely converts string to integer
def safe_int_convert(value):
    """
    Safely convert a string to integer.
    Returns the integer if successful, None if conversion fails.
    """
    # Your code here - use try/except to handle ValueError

    try:
        return int(value)
    except ValueError:
        return None

print(safe_int_convert(123))
print(safe_int_convert("123"))
print(safe_int_convert("asda"))


# Test the function
print("Testing safe integer conversion:")
test_values = ["123", "45.6", "hello", "0", "-10", ""]
for val in test_values:
    result = safe_int_convert(val)
    print(f"'{val}' -> {result}")

print()

# TODO: Create a calculator that handles division by zero
def safe_calculator(num1, num2, operation):
    """
    Perform calculation safely, handling division by zero and invalid operations.
    Returns result or error message.
    """
    # Your code here - handle ZeroDivisionError and invalid operations
    try:
        if operation == "+":
            return num1 + num2
        elif operation == "-":
            return num1 - num2
        elif operation == "*":
            return num1 * num2
        elif operation == "/":
            return num1 / num2
        else:
            return "Error: Invalid operation."
        
    except ZeroDivisionError:
        return "Error: Division by zero."
    except Exception as e:
        return f"Error: {e}"
# Test the calculator
print("Testing safe calculator:")
calculations = [
    (10, 2, "+"),
    (10, 2, "-"), 
    (10, 2, "*"),
    (10, 2, "/"),
    (10, 0, "/"),  # Division by zero
    (10, 2, "%"),  # Invalid operation
]

for num1, num2, op in calculations:
    result = safe_calculator(num1, num2, op)
    print(f"{num1} {op} {num2} = {result}")

print()

# TODO: Write a file reader that handles missing files
def safe_file_reader(filename):
    """
    Read file contents safely, handling missing files and permission errors.
    Returns file contents or None if error occurs.
    """
    # Your code here - handle FileNotFoundError, PermissionError
    try:
        with open(filename, "r") as file:
            content = file.read()
        return content
    except FileNotFoundError:
        print("File not found! Please check the filename.")
        return None
    except PermissionError:
        print(f"Error: Permission denied while reading '{filename}'.")
        return None
    except Exception as e:
        print(f"unexpected error: {e}")
        return None
# Test file reading
print("Testing safe file reader:")
test_files = ["names.txt", "missing_file.txt", "numbers.txt"]
for filename in test_files:
    content = safe_file_reader(filename)
    if content:
        print(f"{filename}: Read {len(content.splitlines())} lines")
    else:
        print(f"{filename}: Could not read file")

print()

# TODO: Create a user input validator for age (must be positive integer)
def get_valid_age():
    """
    Keep asking user for age until they provide a valid positive integer.
    Returns the valid age.
    """
    # Your code here - use while loop with try/except
    # Keep asking until valid input is provided
    while True:
        try:
            age = int(input("How old are you?: "))
            if age <= 0:
                print("Age must be a positive integer. Please try again.")
            else:
                return age
        except ValueError:
            print("Invalid input! Please enter a valid integer.")

# Uncomment to test (but comment out for automated testing)
# CHANGED: Commented out interactive input for automated testing
# print("Testing age validator:")
# age = get_valid_age()
# print(f"Valid age entered: {age}")
print("Age validator function created (interactive test commented out)")

# TODO: Build a menu system that handles invalid choices
def display_menu():
    """Display menu options"""
    print("\n=== Menu ===")
    print("1. Say Hello")
    print("2. Calculate Square")
    print("3. List Numbers")
    print("4. Exit")
    print("============")

def handle_menu_choice(choice):
    """Handle menu choice safely"""
    # Your code here - handle each menu option
    # Return True to continue, False to exit

    try:
        if choice == "1":
            print("Hello, user!")
        elif choice == "2":
            # CHANGED: Removed interactive input for automated testing
            # For testing, we'll use a fixed number
            num = 5  # Fixed number for testing
            print(f"the square of {num} is {num*num}")
        elif choice == "3":
            numbers = [1,2,3,4,5]
            print("here are some numbers: ", numbers)
        elif choice == "4":
            print("exiting... Goodbye!")
            return False
        else:
            print("invalid choice, please try again.")
        return True
    except Exception as e:
        print(f"unexceptet error: {e}")
        return True

def run_menu_system():
    """
    Run a menu system that handles invalid input gracefully.
    """
    print("Starting menu system (enter 'test' to skip interactive mode):")
    
    # For testing purposes, we'll simulate some choices
    test_choices = ["1", "2", "5", "invalid", "4"]
    
    for choice in test_choices:
        print(f"\nSimulating choice: {choice}")
        display_menu()
        
        try:
            should_continue = handle_menu_choice(choice)
            if not should_continue:
                print("Exiting menu system...")
                break
        except Exception as e:
            print(f"Error handling choice: {e}")

# Test menu system
run_menu_system()

# BONUS CHALLENGES:
print("\n=== Bonus Challenges ===")

# TODO: Create a robust data processor
def process_data_safely(data_list):
    """
    Process a list of mixed data types safely.
    - Convert strings to numbers where possible
    - Skip invalid entries
    - Return list of valid numbers and count of skipped items
    """
    valid_numbers = []
    skipped_count = 0

    for item in data_list:
        try:
            number = float(item)
            valid_numbers.append(number)
        except(ValueError, TypeError):
            skipped_count += 1

    return valid_numbers, skipped_count

# Test data processing
print("Testing robust data processor:")
mixed_data = ["123", "45.6", "hello", 67, "89", None, "", "0", -15]
valid_numbers, skipped_count = process_data_safely(mixed_data)
print(f"Valid numbers: {valid_numbers}")
print(f"Skipped items: {skipped_count}")

# TODO: Create a configuration file reader with defaults
def load_config(filename, defaults):
    """
    Load configuration from file, using defaults for missing values.
    Handle missing file gracefully.
    """
    # Your code here
    config = defaults.copy()

    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()  # CHANGED: Assign stripped line back to variable
                if not line or line.startswith("#"):
                    continue
                if "=" in line:
                    key, value = line.split("=", 1)
                    key = key.strip()
                    value = value.strip()

                    # CHANGED: Try to convert to int, then float, then keep as string
                    try:
                        value = int(value)
                    except ValueError:
                        try:
                            value = float(value)
                        except ValueError:
                            pass  # Keep as string

                    config[key] = value

    except FileNotFoundError:
        print(f"config file '{filename} not found. using deafault values.")
    except Exception as e:
        print(f"unexcpected error loading config: {e}")

    return config

# Test configuration loading
print("\nTesting config loader:")
default_config = {
    "name": "Default User",
    "age": 25,
    "city": "Unknown"
}

config = load_config("config.txt", default_config)
print(f"Loaded config: {config}")

print("\nTask 8 completed!")

# HINTS:
# - Use try/except blocks for specific exceptions
# - Common exceptions: ValueError, ZeroDivisionError, FileNotFoundError, PermissionError
# - Use while loops for input validation
# - Return meaningful values (None, False, error messages) when errors occur
# - Always provide user-friendly error messages
# - Consider using multiple except blocks for different error types