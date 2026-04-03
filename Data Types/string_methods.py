# Capitalise
sentence = "python is a simple language"
print(sentence.capitalize())  # Python is a simple language
print(sentence.title())  # Python Is A Simple Language
print(sentence.upper())  # PYTHON IS A SIMPLE LANGUAGE

# All lower
word = "PYTHON"
print(word.lower())

# String Replace
sentence = "I like Python"
print(sentence.replace("Python", "Java"))
print(sentence)

# String Exists
sentence = "I like Apple"
print("Apple" in sentence)
print("Banana" in sentence)

# String with f-strings formatting
name = "Abhishek"
age = "20"
gender = "Male"
# Without f-strings
print("Hi " + name + ", " + "you are " + age + " years old " + gender)
# Using f-strings
print(f"Hi {name}, you are {age} years old {gender}")

# f-strings formatting with expressions
price = 30.21
quantity = 4
total = price * quantity
# Without expressions
print("Total: " + str(total))
# With expressions
print(f"Total: {price * quantity}")