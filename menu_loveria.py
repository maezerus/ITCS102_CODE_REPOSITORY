"""
FEATURES
  * Main menu with 7 topic submenus (print, variables, operators,
    conditionals, loops, lists, functions)
  * Each submenu shows an explanation, the program's source code, then
    runs it so you can see the output
  * Run-your-own-program option (type code, enter RUN to execute it)
  * Input validation: wrong input never crashes the program
"""

import sys
import textwrap
import traceback

WIDTH = 64


# ----------------------------------------------------------------------
# Helper functions (display + input handling)
# ----------------------------------------------------------------------
def line(char="=", width=WIDTH):
    print(char * width)


def header(title):
    print()
    line("=")
    print(title.center(WIDTH))
    line("=")


def pause():
    """Wait for the user so output stays on screen."""
    try:
        input("\nPress Enter to continue...")
    except EOFError:
        pass


def get_choice(prompt, valid):
    """Keep asking until the user types one of the valid options."""
    while True:
        try:
            choice = input(prompt).strip()
        except EOFError:
            print("\nInput closed. Exiting program.")
            sys.exit(0)
        if choice in valid:
            return choice
        print(f"  [!] Invalid choice '{choice}'. "
              f"Please enter one of: {', '.join(valid)}")


def show_and_run(title, explanation, code):
    """Display explanation + source code, then execute the code."""
    header(title)
    print("EXPLANATION:")
    print(textwrap.fill(explanation, WIDTH, initial_indent="  ",
                        subsequent_indent="  "))
    print("\nSOURCE CODE:")
    line("-")
    for number, text in enumerate(code.strip("\n").split("\n"), start=1):
        print(f"{number:>2} | {text}")
    line("-")
    print("OUTPUT:")
    line("-")
    try:
        exec(compile(code, "<demo>", "exec"), {"__name__": "__demo__"})
    except (KeyboardInterrupt, EOFError):
        print("\n  [!] Program interrupted.")
    except Exception as error:  # a demo should never crash the menu
        print(f"  [!] Error while running demo: {error}")
    line("-")
    pause()


# ----------------------------------------------------------------------
# Topic content: (title, explanation, code)
# ----------------------------------------------------------------------
PRINT_PROGRAMS = [
    ("Basic print()",
     "print() displays text on the screen. You can pass several values "
     "separated by commas; 'sep' changes the separator and 'end' changes "
     "what is printed at the end (default is a new line).",
     r'''
print("Hello, World!")
print("Python", "is", "fun")
print("2024", "12", "18", sep="-")
print("Loading", end="...")
print("done!")
'''),
    ("Escape Characters",
     r"Escape characters start with a backslash. \n = new line, "
     r"\t = tab, \\ = backslash, \" = double quote.",
     r'''
print("Line 1\nLine 2")
print("Name:\tMaezzy")
print("Age:\t18")
print("A backslash: \\")
print("She said \"Wow! Python is so awsome!\"")
'''),
    ("f-Strings and Formatting",
     "f-strings let you put variables directly inside text using {}. "
     "Format specifiers control decimals, width, alignment and commas.",
     r'''
name = "maezerus"
price = 1234.5
print(f"Hello, {name}!")
print(f"Price: {price:.2f}")
print(f"Price: PHP {price:,.2f}")
print(f"[{name:>10}]  right aligned")
print(f"[{name:<10}]  left aligned")
print(f"[{name:^10}]  centered")
'''),
    ("Multi-line Text and Repetition",
     "Triple quotes create multi-line strings, and multiplying a string "
     "by a number repeats it - handy for drawing lines and borders.",
     r'''
print("=" * 20)
print("  WELCOME PO!")
print("=" * 20)
print("""This text
spans many
lines.""")
print("-" * 20)
'''),
]

VARIABLE_PROGRAMS = [
    ("Creating Variables and Data Types",
     "A variable is a name that stores a value. Python figures out the "
     "type automatically: int, float, str, bool. Use type() to check.",
     r'''
age = 19
height = 1.65
name = "Matthew"
is_student = True

print(name, "is", age, "years old")
print("Type of age:", type(age))
print("Type of height:", type(height))
print("Type of name:", type(name))
print("Type of is_student:", type(is_student))
'''),
    ("Type Conversion",
     "Use int(), float(), str() and bool() to convert a value from one "
     "type to another. Text from input() is always a string.",
     r'''
text = "42"
number = int(text)
print(number + 8)          # 50

print(float("3.14") * 2)   # 6.28
print("Score: " + str(95))
print(int(7.9))            # cuts off decimals -> 7
print(bool(0), bool("hi"))
'''),
    ("Getting Input into Variables (interactive)",
     "input() reads what the user types and stores it as a string. "
     "Convert it with int() or float() when you need a number.",
     r'''
name = input("Enter your name: ")
try:
    age = int(input("Enter your age: "))
    print(f"Hello {name}! Next year you will be {age + 1}.")
except ValueError:
    print("Age must be a whole number!")
'''),
    ("Multiple Assignment, Swapping and Constants",
     "Python can assign several variables in one line and swap values "
     "without a temporary variable. By convention, CONSTANTS are "
     "written in UPPERCASE.",
     r'''
a, b, c = 1, 2, 3
print("a, b, c =", a, b, c)

x = y = 10
print("x and y:", x, y)

a, b = b, a
print("after swap: a =", a, ", b =", b)

PI = 3.14159
radius = 5
print("Circle area:", PI * radius ** 2)
'''),
]

OPERATOR_PROGRAMS = [
    ("Arithmetic Operators",
     "+ add, - subtract, * multiply, / divide (float), // floor "
     "division, % remainder (modulo), ** exponent.",
     r'''
a, b = 17, 5
print("a + b  =", a + b)
print("a - b  =", a - b)
print("a * b  =", a * b)
print("a / b  =", a / b)
print("a // b =", a // b)
print("a % b  =", a % b)
print("a ** b =", a ** b)
'''),
    ("Comparison Operators",
     "Comparison operators compare two values and return True or "
     "False: ==, !=, >, <, >=, <=.",
     r'''
x, y = 10, 20
print("x == y:", x == y)
print("x != y:", x != y)
print("x > y :", x > y)
print("x < y :", x < y)
print("x >= 10:", x >= 10)
print("y <= 15:", y <= 15)
'''),
    ("Logical Operators",
     "and -> True if both are True. or -> True if at least one is True. "
     "not -> reverses the result.",
     r'''
age = 20
has_id = True

print("Adult with ID:", age >= 18 and has_id)
print("Child or has ID:", age < 18 or has_id)
print("Not adult:", not (age >= 18))
print("True and False =", True and False)
print("True or False  =", True or False)
'''),
    ("Assignment, Membership and Identity Operators",
     "Augmented assignment (+=, -=, *=, /=) updates a variable. 'in' "
     "checks membership, 'is' checks if two names point to the same "
     "object.",
     r'''
score = 10
score += 5
print("After += 5 :", score)
score *= 2
print("After *= 2 :", score)
score -= 4
print("After -= 4 :", score)

fruits = ["apple", "banana", "mango"]
print("'apple' in fruits :", "apple" in fruits)
print("'grape' not in fruits:", "grape" not in fruits)

p = None
print("p is None:", p is None)
'''),
]

CONDITIONAL_PROGRAMS = [
    ("if / elif / else - Grade Checker (interactive)",
     "if runs a block when a condition is True. elif checks another "
     "condition, and else runs when nothing above matched.",
     r'''
try:
    grade = float(input("Enter your grade (0-100): "))
    if grade >= 90:
        print("Excellent! Grade A")
    elif grade >= 80:
        print("Very good! Grade B")
    elif grade >= 70:
        print("Good. Grade C")
    elif grade >= 60:
        print("Passed. Grade D")
    elif grade >= 0:
        print("Failed. Grade F")
    else:
        print("Grade cannot be negative.")
except ValueError:
    print("Please enter a number.")
'''),
    ("Even or Odd, Positive or Negative (interactive)",
     "The % operator gives the remainder. A number with remainder 0 "
     "when divided by 2 is even.",
     r'''
try:
    n = int(input("Enter an integer: "))
    if n % 2 == 0:
        print(n, "is EVEN")
    else:
        print(n, "is ODD")

    if n > 0:
        print(n, "is positive")
    elif n < 0:
        print(n, "is negative")
    else:
        print("The number is zero")
except ValueError:
    print("That is not a valid integer.")
'''),
    ("Nested Conditionals - Leap Year (interactive)",
     "Conditions can be placed inside other conditions. A year is a "
     "leap year if divisible by 4, except century years, which must "
     "also be divisible by 400.",
     r'''
try:
    year = int(input("Enter a year: "))
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                print(year, "is a leap year")
            else:
                print(year, "is NOT a leap year")
        else:
            print(year, "is a leap year")
    else:
        print(year, "is NOT a leap year")
except ValueError:
    print("Please enter a whole number.")
'''),
    ("Simple Calculator and Ternary Expression (interactive)",
     "Use if/elif to select an operation. A ternary expression "
     "'A if condition else B' is a one-line if/else.",
     r'''
try:
    a = float(input("First number : "))
    op = input("Operator (+ - * /): ")
    b = float(input("Second number: "))

    if op == "+":
        print("Result:", a + b)
    elif op == "-":
        print("Result:", a - b)
    elif op == "*":
        print("Result:", a * b)
    elif op == "/":
        print("Result:", a / b if b != 0 else "Cannot divide by zero")
    else:
        print("Unknown operator")
except ValueError:
    print("Please enter valid numbers.")
'''),
]

LOOP_PROGRAMS = [
    ("for Loop with range()",
     "A for loop repeats a block for every item in a sequence. "
     "range(start, stop, step) generates numbers (stop is excluded).",
     r'''
print("Count 1 to 5:")
for i in range(1, 6):
    print(i, end=" ")

print("\nEven numbers 2 to 10:")
for i in range(2, 11, 2):
    print(i, end=" ")

print("\nLetters in 'Python':")
for letter in "Python":
    print(letter, end=" ")
print()
'''),
    ("while Loop - Countdown",
     "A while loop repeats as long as its condition is True. Make sure "
     "something inside the loop eventually makes the condition False.",
     r'''
count = 5
while count > 0:
    print("Countdown:", count)
    count -= 1
print("Blast off!")
'''),
    ("break and continue",
     "break stops the loop completely. continue skips the rest of the "
     "current round and jumps to the next one.",
     r'''
print("Skipping 3 with continue:")
for i in range(1, 6):
    if i == 3:
        continue
    print(i, end=" ")

print("\nStopping at 4 with break:")
for i in range(1, 10):
    if i == 4:
        break
    print(i, end=" ")
print()
'''),
    ("Nested Loops - Multiplication Table and Pattern",
     "A loop inside another loop runs completely for each round of the "
     "outer loop. Useful for tables and patterns.",
     r'''
print("Multiplication table (1-5):")
for row in range(1, 6):
    for col in range(1, 6):
        print(f"{row * col:>4}", end="")
    print()

print("\nStar pattern:")
for i in range(1, 6):
    print("*" * i)
'''),
    ("Sum and Factorial (interactive)",
     "Loops can accumulate results. Here we add 1..n and multiply "
     "1 x 2 x ... x n.",
     r'''
try:
    n = int(input("Enter a positive integer: "))
    if n < 1:
        print("Please enter a number of at least 1.")
    else:
        total = 0
        factorial = 1
        for i in range(1, n + 1):
            total += i
            factorial *= i
        print(f"Sum of 1 to {n} = {total}")
        print(f"{n}! = {factorial}")
except ValueError:
    print("That is not a whole number.")
'''),
]

LIST_PROGRAMS = [
    ("Creating, Accessing and Slicing Lists",
     "A list stores multiple items in order. Indexes start at 0 and "
     "negative indexes count from the end. Slicing uses [start:stop].",
     r'''
fruits = ["apple", "banana", "cherry", "mango", "grape"]
print("List        :", fruits)
print("First item  :", fruits[0])
print("Last item   :", fruits[-1])
print("Slice [1:4] :", fruits[1:4])
print("First three :", fruits[:3])
print("Reversed    :", fruits[::-1])
print("Length      :", len(fruits))
'''),
    ("Adding, Changing and Removing Items",
     "append() adds to the end, insert() adds at a position, remove() "
     "deletes by value, pop() deletes by index and returns the item.",
     r'''
nums = [10, 20, 30]
nums.append(40)
print("append(40)   :", nums)
nums.insert(1, 15)
print("insert(1,15) :", nums)
nums[0] = 5
print("nums[0] = 5  :", nums)
nums.remove(30)
print("remove(30)   :", nums)
removed = nums.pop()
print("pop() ->", removed, ":", nums)
'''),
    ("Sorting and Searching",
     "sort() sorts the list itself; sorted() returns a new sorted "
     "list. Use 'in' to check for an item and index()/count() to "
     "search.",
     r'''
scores = [88, 92, 75, 92, 60]
print("Original :", scores)
print("Sorted   :", sorted(scores))
print("Descending:", sorted(scores, reverse=True))
print("92 in list?", 92 in scores)
print("Index of 75:", scores.index(75))
print("Count of 92:", scores.count(92))
scores.sort()
print("After sort():", scores)
'''),
    ("List Statistics and Looping",
     "Built-in functions sum(), min(), max() and len() make quick "
     "statistics. Loop through a list with for, or use enumerate() "
     "to also get the position.",
     r'''
grades = [85, 90, 78, 92, 88]
print("Total  :", sum(grades))
print("Highest:", max(grades))
print("Lowest :", min(grades))
print("Average:", sum(grades) / len(grades))

for position, grade in enumerate(grades, start=1):
    print(f"Student {position}: {grade}")
'''),
    ("List Comprehension",
     "A list comprehension builds a new list in a single line: "
     "[expression for item in iterable if condition].",
     r'''
squares = [n ** 2 for n in range(1, 8)]
print("Squares:", squares)

evens = [n for n in range(1, 21) if n % 2 == 0]
print("Evens  :", evens)

words = ["python", "is", "awesome"]
upper = [w.upper() for w in words]
print("Upper  :", upper)
'''),
]

FUNCTION_PROGRAMS = [
    ("Defining and Calling Functions",
     "A function is a reusable block of code created with 'def'. "
     "Call it by name followed by parentheses.",
     r'''
def greet():
    print("Hello from a function!")

def greet_person(name):
    print(f"Hello, {name}! Welcome to Python.")

greet()
greet_person("Ana")
greet_person("Ben")
'''),
    ("Parameters, Default and Keyword Arguments",
     "Parameters receive values. A default value is used when no "
     "argument is given, and keyword arguments let you pass values by "
     "name in any order.",
     r'''
def introduce(name, age=18, city="Lucena"):
    print(f"{name}, {age} years old, from {city}")

introduce("Juan")
introduce("Maria", 20)
introduce("Pedro", city="Quezon")
introduce(city="Manila", name="Ana", age=22)
'''),
    ("Return Values",
     "return sends a result back to the caller. A function can return "
     "several values at once (as a tuple).",
     r'''
def add(a, b):
    return a + b

def min_max(numbers):
    return min(numbers), max(numbers)

def is_even(n):
    return n % 2 == 0

print("add(3, 4)       =", add(3, 4))
low, high = min_max([4, 9, 1, 7])
print("min and max     =", low, high)
print("is_even(10)     =", is_even(10))
'''),
    ("*args and **kwargs",
     "*args collects any number of positional arguments into a tuple. "
     "**kwargs collects named arguments into a dictionary.",
     r'''
def total(*numbers):
    return sum(numbers)

def show_profile(**info):
    for key, value in info.items():
        print(f"  {key}: {value}")

print("total(1,2,3)       =", total(1, 2, 3))
print("total(10,20,30,40) =", total(10, 20, 30, 40))
print("Profile:")
show_profile(name="Juan", age=19, course="BSIT")
'''),
    ("Recursion and Lambda",
     "A recursive function calls itself until it reaches a base case. "
     "A lambda is a small one-line anonymous function.",
     r'''
def factorial(n):
    if n <= 1:                 # base case
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("5! =", factorial(5))
print("Fibonacci:", [fibonacci(i) for i in range(10)])

square = lambda x: x * x
print("square(9) =", square(9))
'''),
]

# Main-menu number -> (topic name, short description, programs)
TOPICS = {
    "1": ("Print Statements",
          "Displaying output with print(), escape characters, f-strings.",
          PRINT_PROGRAMS),
    "2": ("Variables",
          "Storing data, data types, type conversion and user input.",
          VARIABLE_PROGRAMS),
    "3": ("Operators",
          "Arithmetic, comparison, logical and assignment operators.",
          OPERATOR_PROGRAMS),
    "4": ("Conditionals",
          "Making decisions with if, elif and else.",
          CONDITIONAL_PROGRAMS),
    "5": ("Loops",
          "Repeating code with for and while, break and continue.",
          LOOP_PROGRAMS),
    "6": ("Lists",
          "Storing collections: indexing, slicing, methods, comprehension.",
          LIST_PROGRAMS),
    "7": ("Functions",
          "Reusable code: parameters, return values, recursion, lambda.",
          FUNCTION_PROGRAMS),
}


# ----------------------------------------------------------------------
# Submenu
# ----------------------------------------------------------------------
def topic_menu(key):
    name, description, programs = TOPICS[key]
    valid = [str(i) for i in range(1, len(programs) + 1)]
    valid += [str(len(programs) + 1), "0"]
    all_option = str(len(programs) + 1)

    while True:
        header(f"TOPIC: {name.upper()}")
        print(textwrap.fill(description, WIDTH))
        print()
        for number, program in enumerate(programs, start=1):
            print(f"  [{number}] {program[0]}")
        print(f"  [{all_option}] Run ALL programs in this topic")
        print("  [0] Back to Main Menu")
        line("-")

        choice = get_choice("Select a program: ", valid)
        if choice == "0":
            return
        if choice == all_option:
            for title, explanation, code in programs:
                show_and_run(title, explanation, code)
        else:
            title, explanation, code = programs[int(choice) - 1]
            show_and_run(title, explanation, code)


# ----------------------------------------------------------------------
# Run user-defined programs
# ----------------------------------------------------------------------
def run_user_program():
    while True:
        header("RUN YOUR OWN PYTHON PROGRAM")
        print("Type your Python code below, one line per prompt.")
        print("Keep indentation by typing spaces (e.g. 4 spaces).")
        print("  RUN    -> execute your program")
        print("  CLEAR  -> start over")
        print("  CANCEL -> go back to the main menu")
        line("-")

        lines = []
        while True:
            try:
                text = input(f"{len(lines) + 1:>3} >>> ")
            except EOFError:
                return
            command = text.strip().upper()

            if command == "CANCEL":
                return
            if command == "CLEAR":
                lines.clear()
                print("  Code cleared. Start typing again.")
                continue
            if command == "RUN":
                if not any(item.strip() for item in lines):
                    print("  [!] You haven't typed any code yet.")
                    continue
                break
            lines.append(text)

        code = "\n".join(lines)
        print()
        line("-")
        print("OUTPUT:")
        line("-")
        try:
            exec(compile(code, "<your program>", "exec"),
                 {"__name__": "__main__"})
        except SyntaxError as error:
            print(f"  [!] Syntax error on line {error.lineno}: {error.msg}")
        except (KeyboardInterrupt, EOFError):
            print("\n  [!] Program interrupted.")
        except Exception:
            print("  [!] Your program raised an error:")
            print(textwrap.indent(traceback.format_exc(limit=0).strip(),
                                  "      "))
        line("-")

        again = get_choice("\nRun another program? (No/Yes): ",
                           ["no", "yes", "No", "Yes"])
        if again.lower() == "yes":
            return


# ----------------------------------------------------------------------
# User guide
# ----------------------------------------------------------------------
def user_guide():
    header("USER GUIDE")
    guide = """
HOW TO NAVIGATE
  1. Type the number of the option you want and press Enter.
  2. Options 1-7 open a topic submenu with sample programs.
  3. In a submenu, choose a program to see its explanation, source
     code and live output. Enter 0 to return to the main menu.
  4. Option 8 lets you type and run your own Python code.
  5. Option 0 exits the program.

RUNNING YOUR OWN PROGRAM (Option 8)
  1. Type your code line by line at the >>> prompt.
  2. Indent blocks with spaces (for example under if/for/def).
  3. Type RUN to execute, CLEAR to restart, CANCEL to go back.
  4. The output (or any error message) appears below your code.

TIPS
  * Programs marked "(interactive)" will ask you to type values.
  * Invalid input never crashes the menu - you'll be asked again.
  * Press Ctrl+C at any time to stop a running demo.
"""
    print(guide)
    pause()


# ----------------------------------------------------------------------
# Main menu
# ----------------------------------------------------------------------
def main_menu():
    valid = list(TOPICS.keys()) + ["8", "9", "0"]

    while True:
        header("ITCS102: MENU")
        print("HELLO! WHAT DO YOU WANT TO KNOW TODAY? (choose a number)")
        line("-")
        for key, (name, _, _) in TOPICS.items():
            print(f"  [{key}] {name}")
        print("  [8] Run Your Own Python Program")
        print("  [9] User Guide")
        print("  [0] Exit")
        line("-")

        choice = get_choice("Enter your choice: ", valid)
        if choice in TOPICS:
            topic_menu(choice)
        elif choice == "8":
            run_user_program()
        elif choice == "9":
            user_guide()
        else:
            print("\nThank you for using this menu. "
                  "Goodbye!")
            return


if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\nProgram stopped by user. Goodbye!")