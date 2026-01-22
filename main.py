"""
Unit 01 - Functions - Block 01 - Introduction to Functions
Pair Programming Lab: Functions Boot Camp
Names: ______________________  ______________________  (______________________)

Instructions:
- Complete each TODO.
- Run after each function to test.
- Use parameters + return whenever possible.

Roles (switch halfway)

Driver: types, runs the code, shares screen/keyboard

Navigator: reads instructions, watches for mistakes, explains “why”

(Optional 3rd) Coach: checks requirements, tests edge cases, keeps time

0–3 min: Assign roles, create file, run it once (expect failures).
3–15 min: Complete Parts A–C + run tests after each function.
15 min: Switch Driver/Navigator.
15–25 min: Complete Parts D–E.
25–30 min: Clean up: confirm all tests run, add names, push to GitHub

Each person will turn in a complete copy.  So make sure all of the work is present for both students.

When finished turn this in on Github and Canvas.

This portion is worth 15 points.
"""

print("\n=== PART A: Warm-up Functions ===\n")

def say_hello(name):

    print("Hello, " + name + "!")


def add_numbers(a, b):

    return a + b

def multiply(a, b):

    return a * b


print("\n=== PART B: Return vs Print ===\n")

def double_value(x):

    return x * 2

def report_double(x):

    result = double_value(x)
    print("Double of", x, "is", result)


print("\n=== PART C: Mini Challenge (Make it Useful) ===\n")

def fahrenheit_to_celsius(f):

    c = (f - 32) * 5 / 9
    return c


def is_even(n):

    return n % 2 == 0

print("\n=== PART D: Scope Puzzle (No try/except) ===\n")

def make_username(first, last):

    first_initial = first[0]
    username = first_initial + last
    return username.lower()


def add_tax(price, tax_rate):

    tax_amount = price * tax_rate
    total = price + tax_amount
    return total


print("\n=== PART E: Final Team Challenge (1 function, 3 tests) ===\n")

def even(n):
    pass


def describe_number(n):

    even_or_odd = "odd"
    if even(n):
        even_or_odd = "even"

    sign = "zero"
    if n > 0:
        sign = "positive"
    elif n < 0:
        sign = "negative"

    print(f"{even_or_odd} {sign}")


# ============================
# TEST ZONE (Do not delete)
# ============================

# Part A tests
say_hello("Nick")
say_hello("Ada")

print("add_numbers(3, 4) =", add_numbers(3, 4))
print("add_numbers(-2, 10) =", add_numbers(-2, 10))

print("multiply(3, 5) =", multiply(3, 5))
print("multiply(-2, 8) =", multiply(-2, 8))

# Part B tests
print("double_value(7) =", double_value(7))
print("double_value(0) =", double_value(0))
report_double(7)
report_double(12)

# Part C tests
print("fahrenheit_to_celsius(68) =", fahrenheit_to_celsius(68))
print("fahrenheit_to_celsius(32) =", fahrenheit_to_celsius(32))

print("is_even(10) =", is_even(10))
print("is_even(7) =", is_even(7))

# Part D tests
print("make_username('Ada', 'Lovelace') =", make_username("Ada", "Lovelace"))
print("make_username('Grace', 'Hopper') =", make_username("Grace", "Hopper"))

print("add_tax(10.00, 0.07) =", add_tax(10.00, 0.07))
print("add_tax(50.00, 0.05) =", add_tax(50.00, 0.05))

# Part E tests (3 required)
print("describe_number(6) =", describe_number(6))
print("describe_number(-3) =", describe_number(-3))
print("describe_number(0) =", describe_number(0))
