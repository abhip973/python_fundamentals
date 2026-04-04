# Basic Input from the user
name = input("Enter your name: ")
print(f"Hello {name}!")
print(type(name))

# Multiple Inputs
weight = input("Enter your weight: ")
age = input("Enter your age: ")
sibling_name = input("Enter your sibling name: ")
print(f"Hi {name}, your weight is {weight} and your age is {age} years old and your sibling name is {sibling_name}")

# Getting Numeric Input
sibling_age = int(input("Enter your sibling age: "))
print(type(sibling_age))

# Getting Float Input
height = float(input("Enter your height: "))
print(type(height))

# Simple Calculator
first_number = float(input("Enter your first number: "))
second_number = float(input("Enter your second number: "))
sum = first_number + second_number
print(f"Total is {sum}")